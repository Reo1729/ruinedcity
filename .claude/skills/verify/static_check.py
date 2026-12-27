#!/usr/bin/env python3
"""送信前の静的チェック: python3 static_check.py [index.html dev/index.html]
全<script>の構文、個人情報、AIモデル名の増加、開発版/公開版の noindex、BGMの出典を調べる。NGがあれば終了コード1。"""
import re, subprocess, sys, tempfile, os
ROOT = subprocess.check_output(['git', 'rev-parse', '--show-toplevel'], text=True).strip()
os.chdir(ROOT)
files = sys.argv[1:] or ['index.html', 'dev/index.html']
bad = 0
def report(ok, msg):
    global bad
    bad += not ok
    print(('OK  ' if ok else 'NG  ') + msg)
# 音声の形式の名前（リプレイの動画を保存する所）は数えない
CODEC = r"codec:'opus'|codecs=vp[89],opus|OpusHead|A_OPUS|VP8 \+ Opus|await opus\(pcm\)|async function opus\(c\)|let opus=false|opus=!!\(s&&s\.supported\)|if\(opus\) for"

def names(t):
    return {w: len(re.findall('(?<!oct)' + w + '(?!h)', re.sub(CODEC, '', t), re.I)) for w in ('claude', 'opus', 'sonnet', 'gpt-', 'chatgpt')}
def base(f):
    r = subprocess.run(['git', 'show', 'origin/main:' + f], capture_output=True)
    return r.stdout.decode('utf8', 'replace') if r.returncode == 0 else ''
for f in files:
    t = open(f, encoding='utf8').read()
    n = err = 0
    for m in re.finditer(r'<script([^>]*)>(.*?)</script>', t, re.S):
        attr, code = m.groups()
        if 'src=' in attr or not code.strip() or re.search(r'type=["\'](?!module|text/javascript)', attr):
            continue
        n += 1
        with tempfile.NamedTemporaryFile('w', suffix='.mjs' if 'module' in attr else '.cjs', delete=False, encoding='utf8') as h:
            h.write(code)
        r = subprocess.run(['node', '--check', h.name], capture_output=True, text=True)
        os.unlink(h.name)
        if r.returncode:
            err += 1
            print(f'    {f}: {t.count(chr(10), 0, m.start())+1}行目からのscript:', r.stderr[:400])
    report(n > 0 and err == 0, f'{f}: script {n}個の構文')
    # 行末の // の説明に、次の行の処理が巻き込まれて動かなくなっていないか（8.5.0 までに5か所あった）
    sw = [f'{t.count(chr(10), 0, m.start()) + 1}行' for m in re.finditer(r'(?m)(?<![:\'"\\/])//([^\n]{8,600})$', t)
          if re.search(r'(?:[a-z,)] )(?:if\(.*\) *(?:return|continue|break)\b.*;|[A-Za-z_$][\w$.]*\([^)]*[,(].*\);)$', m.group(1).rstrip())]
    report(not sw, f'{f}: 説明書きに巻き込まれた処理 {sw or "なし"}')
    # 通信ライブラリに同梱された開発者一覧があるので、公開済みの版に無いアドレスだけをNGにする
    # 埋め込み画像の長い文字列で止まらないよう、@ の前後だけを見る
    pat = r'[\w.+-]{1,64}@(?:gmail|icloud|yahoo|outlook|hotmail)\.\w+'
    find = lambda x: {m for i in re.finditer('@(?:gmail|icloud|yahoo|outlook|hotmail)', x) for m in re.findall(pat, x[max(0, i.start()-64):i.end()+12])}
    mail = find(t) - find(base(f))
    report(not mail, f'{f}: 新しく混ざったメールアドレス {len(mail)}件')
    a, b = names(t), names(base(f))
    up = {k: (b[k], a[k]) for k in a if a[k] > b[k]}
    report(not up, f'{f}: AIモデル名の増加 {up or "なし"}（origin/main 比）')
    want = f.startswith('dev/')
    report(('noindex' in t) == want, f'{f}: noindex は{"あり" if want else "なし"}が正しい')
credits = open('bgm/CREDITS.md', encoding='utf8').read()
miss = [x for x in os.listdir('bgm') if x.endswith('.mp3') and x not in credits]
report(not miss, f'bgm/CREDITS.md に無い曲 {miss or "なし"}')
print('\n結果:', 'すべてOK' if not bad else f'NG {bad}件')
sys.exit(bool(bad))
