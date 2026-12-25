---
name: verify
description: ゲームを実際に動かして変更を確かめる。index.html か dev/index.html を変えたら、完了と報告する前・push する前に必ず使う。文書だけの変更では使わない。
---
# 動作確認

1. **静的チェック**: `python3 .claude/skills/verify/static_check.py`
   全scriptの構文、メールアドレスやAIモデル名の混入、noindex、BGMの出典。
2. **実際に遊ばせる**: 変えた版とステージだけを選ぶ（1ステージ約1分半）。
   - 公開版 `python3 .claude/skills/verify/play_check.py --file index.html --stages 0,5`
   - 開発版 `python3 .claude/skills/verify/play_check.py --file dev/index.html --stages 0,5`
   - 全体に関わる変更（移動・当たり判定・CPU・描画）は `--stages all`。30分以上かかるので、裏で回す。同時に2つ以上は動かさない。
   - 起動、全ステージのスポーン、5対5のCPU戦、JSエラーを調べ、`/tmp/verify` に画像を残す。
3. **画像を自分の目で見る**: `menu.png`、`stage*_start.png`、`stage*_end.png` を開き、欠け・ちらつき・浮き・文字のはみ出しを探す。
4. **壊しにいく**: 変えた所を、連打・途中で戻る・スマホの画面幅・極端な設定で試す。上の2つのチェックでは、変えた機能そのものは見ていない。そこを試す短い確認を毎回書く。
5. **報告**: 何を動かし、何を見たかを、出力の「結果:」の行と一緒に書く。試していないことは「未確認」と書く。

NGが1つでもあれば、原因が分かるまで push しない。チェックの側が間違っていた時は、チェックを直してから回し直す。
通信対戦、アカウント、音は、このチェックでは確かめられない。
