#!/usr/bin/env python3
"""ゲームを実際のブラウザで動かして確かめる。
  python3 play_check.py --file index.html --stages 0,5 --seconds 40 --out /tmp/verify
  --stages all で全バトルステージ。--dev は不要（--file dev/index.html を渡す）。
やること: 起動 → 全ステージで互いのスポーンが見えないか計算 → 各ステージを画面のボタンから開始し
5対5のCPU戦を進める → 開始直後と終わりに撮影 → JSエラーを集計。NGがあれば終了コード1。
時計はブラウザ側で進めるので、描画の遅い環境でも試合時間は変わらない。"""
import argparse, functools, http.server, os, subprocess, sys, threading, time
from playwright.sync_api import sync_playwright
ap = argparse.ArgumentParser()
ap.add_argument('--file', default='index.html')
ap.add_argument('--stages', default='0')
ap.add_argument('--seconds', type=int, default=40)
ap.add_argument('--level', type=int, default=10)
ap.add_argument('--out', default='/tmp/verify')
a = ap.parse_args()
ROOT = subprocess.check_output(['git', 'rev-parse', '--show-toplevel'], text=True).strip()
os.makedirs(a.out, exist_ok=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *x): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{srv.server_port}/{a.file}'
bad = []; errors = []
def check(ok, msg):
    print(('OK  ' if ok else 'NG  ') + msg, flush=True)
    if not ok: bad.append(msg)
SPAWN = """i=>{ buildMap(i); let leaks=0, n=0; const h=1.6;
  for(let x=0;x<5;x++) for(let y=0;y<5;y++){ const p=spawnSlot('A',x).p, q=spawnSlot('B',y).p; n++;
    if(clearLine(new V3(p.x,p.y+h,p.z), new V3(q.x,q.y+h,q.z), 0, null, true)) leaks++; }
  return {name:MAPS[i].jp, leaks, n}; }"""
SETUP = """lv=>{ createBots=function(){ const five=t=>OPS.filter(o=>o.team===t).slice(0,5);
    buildActors(five('A'),five('B'),false); };
  GAME.diff=lv-1; window.__draw=renderer.render; }"""
STATE = """()=>({phase:GAME.phase, idx:GAME.stage, stage:MAPS[GAME.stage].jp, round:GAME.round, a:GAME.roundA, b:GAME.roundB,
  bots:actors.length, dead:actors.filter(x=>!x.alive).length, pos:actors.map(x=>[x.pos.x,x.pos.y,x.pos.z]),
  nan:actors.filter(x=>![x.pos.x,x.pos.y,x.pos.z].every(Number.isFinite)).length})"""
def boot(b):
    pg = b.new_page(viewport={'width': 1280, 'height': 720})
    pg.route('**/*', lambda r: r.continue_() if r.request.url.startswith(('http://127.0.0.1', 'data:', 'blob:')) else r.abort())
    pg.on('pageerror', lambda e: errors.append(str(e)[:300]))
    pg.on('console', lambda m: errors.append('console: ' + m.text[:300])
          if m.type == 'error' and 'Failed to load resource' not in m.text else None)
    pg.clock.install()
    pg.goto(url, wait_until='load', timeout=180000)
    pg.clock.run_for(1500)
    return pg
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'])
    t0 = time.time(); pg = boot(b)
    check(pg.evaluate("typeof GAME==='object' && GAME.phase==='menu'"), f'{a.file} が起動してメニューが出る（{time.time()-t0:.0f}秒）')
    pg.screenshot(path=f'{a.out}/menu.png')
    allst = pg.evaluate('battleStageList()')
    stages = allst if a.stages == 'all' else [int(x) for x in a.stages.split(',')]
    for i in allst:
        r = pg.evaluate(SPAWN, i)
        check(r['leaks'] == 0, f"{r['name']}: スポーン同士が見える組 {r['leaks']}/{r['n']}")
    pg.close()
    for i in stages:
        try:
            pg = boot(b); before = len(errors); t0 = time.time()
            pg.evaluate(SETUP, a.level)
            pg.evaluate("i=>document.querySelector(`#stageSel [data-stage=\"${i}\"]`).click()", i)
            pg.evaluate("i=>{ MENU_RANDOM=false; MENU_STAGE=GAME.stage=i; }", i)   # 開発版は選択ボタンの作りが違う
            pg.evaluate("()=>{ renderer.render=()=>{}; }")
            pg.evaluate("document.getElementById('start').click()"); pg.clock.run_for(500)
            pg.evaluate("document.getElementById('bfStart').click()")
            for _ in range(140):
                pg.clock.run_for(500)
                if pg.evaluate("GAME.phase") == 'live': break
            s0 = pg.evaluate(STATE)
            def shot(tag):
                pg.evaluate("()=>{ renderer.render=window.__draw; }"); pg.clock.run_for(50)
                pg.screenshot(path=f'{a.out}/stage{i}_{tag}.png'); pg.evaluate("()=>{ renderer.render=()=>{}; }")
            shot('start')
            moved = 0; dead = 0; s = s0
            for _ in range(a.seconds):
                pg.clock.run_for(1000); s = pg.evaluate(STATE); dead = max(dead, s['dead'])
                moved = max(moved, sum(1 for u, v in zip(s0['pos'], s['pos']) if sum((c-d)**2 for c, d in zip(u, v)) > 9))
                if s['nan'] or s['phase'] == 'over': break
            shot('end'); n = len(errors) - before
            check(s['idx'] == i and s0['phase'] == 'live' and s['nan'] == 0 and moved >= 5 and n == 0,
                  f"{s['stage']}（指定{i}/実際{s['idx']}）: CPU戦 {a.seconds}秒 開始={s0['phase']} 動いた人数={moved}/{s['bots']} 最大死亡={dead} "
                  f"スコア={s['a']}-{s['b']} エラー={n}（実時間{time.time()-t0:.0f}秒）")
            pg.close()
        except Exception as e:
            check(False, f'ステージ{i}: 途中で止まった {str(e)[:200]}')
    b.close()
for e in list(dict.fromkeys(errors))[:10]: print('    JSエラー:', e)
if errors and not any('エラー' in x for x in bad): bad.append('JSエラー')
print('\n画像:', a.out); print('結果:', 'すべてOK' if not bad else f'NG {len(bad)}件')
sys.exit(bool(bad))
