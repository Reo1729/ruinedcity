# BGM クレジット（ステージ曲）

`bgm/` フォルダの MP3 と、その出典・ライセンスです。
ゲーム内では「設定 → BGMクレジット」に同じ内容が出ます（コードの `STAGE_BGM` 表から自動で作る）。
取得日：2026-12-18。各曲は「ループ再生用に一部を切り出し、つなぎ目を約1秒クロスフェード、音量をそろえ（基本 -16 LUFS。ゲーム内の中域カット後に揃うよう、
巨人の家 -15、荒野の駅町 -14.7、低音が強く頭打ちが深くなる堀割の宿場町のみ -17）、44.1kHz ステレオ 128kbps の MP3 に変換」しています（＝改変あり。CC BY の「変更した旨の表示」）。

## ライセンスの確認方法
- **incompetech.com（Kevin MacLeod）**：公式のライセンスページ（https://incompetech.com/music/royalty-free/licenses/ ）の
  クレジット生成文で **Creative Commons: By Attribution 4.0**（http://creativecommons.org/licenses/by/4.0/ ）を確認。
  推奨表記：`"曲名" Kevin MacLeod (incompetech.com) / Licensed under Creative Commons: By Attribution 4.0 License / http://creativecommons.org/licenses/by/4.0/`
  曲のページ：`https://incompetech.com/music/royalty-free/index.html?isrc=<ISRC>`（公式カタログ pieces.json の ISRC）
- **opengameart.org**：各曲ページのライセンス欄を取得して確認。

## 使っている曲（15曲）
| ステージ（MAPS の name） | ファイル | 曲名 | 作者 | ライセンス | 出典 | 使った部分（原曲の秒）| ループ長 |
|---|---|---|---|---|---|---|---|
| DOWNTOWN 夜の大都会 | downtown.mp3 | Voltaic | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1600056 | 16.24–152.24 | 136.0 s |
| ABYSSAL LAB 深海研究所 | abyssal_lab.mp3 | Nightmare Machine | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1700048 | 14.00–126.34 | 112.3 s |
| OLD TOWN 丘の旧市街 | old_town.mp3 | El Magicia | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100242 | 5.00–135.37 | 130.4 s |
| JUNGLE RUINS 密林の遺跡 | jungle_ruins.mp3 | Trouble with Tribals | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN2000002 | 2.52–136.23 | 133.7 s |
| CANAL POST TOWN 堀割の宿場町 | canal_post_town.mp3 | Big Mojo | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100306 | 33.69–140.36 | 106.7 s |
| GIANT HOUSE 巨人の家 | giant_house.mp3 | Toy Soldiers | Zane Little Music | CC0 | https://opengameart.org/content/toy-soldiers | 22.22–128.89 | 106.7 s |
| WOODLAND FIELD 森のフィールド | woodland_field.mp3 | Movement Proposition | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100778 | 2.39–86.20 | 83.8 s |
| FACTORY 廃工場 | factory.mp3 | In a Heartbeat | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100197 | 7.62–122.08 | 114.5 s |
| DUSK SCHOOL 黄昏の学舎 | dusk_school.mp3 | Unity | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1400014 | 2.58–126.01 | 123.4 s |
| ORBITAL STATION 宇宙ステーション | orbital_station.mp3 | Space Fighter Loop | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100672 | 22.00–92.74 | 70.7 s |
| KARAKURI CASTLE 絡繰城 | karakuri_castle.mp3 | Blackmoor Ninjas (Battle Theme)（声なし版） | Matthew Pablo（http://www.matthewpablo.com） | CC BY 3.0 | https://opengameart.org/content/blackmoor-ninjas-battle-theme | 3.05–116.00 | 112.9 s |
| CRUISE LINER 豪華客船 | cruise_liner.mp3 | Rollin at 5 | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1400029 | 0.33–110.04 | 109.7 s |
| SUMMIT OBSERVATORY 雪山の天文台（新） | summit_observatory.mp3 | Darkling | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1700050 | 3.42–126.85 | 123.4 s |
| MIDNIGHT FUNFAIR 真夜中の廃遊園地（新） | midnight_funfair.mp3 | Overriding Concern | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100122 | 35.99–163.99 | 128.0 s |
| FRONTIER JUNCTION 荒野の駅町（新） | frontier_junction.mp3 | Showdown（Battle の部分） | Eliot Corley（ChaosIsHarmony、OGA名 el-corleo） | CC BY 3.0 | https://opengameart.org/content/showdown | 2.19–60.99（Showdown - Battle.mp3）| 58.8 s |

ライセンス本文：CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ ／ CC BY 3.0 https://creativecommons.org/licenses/by/3.0/ ／ CC0 https://creativecommons.org/publicdomain/zero/1.0/

### 注意
- Matthew Pablo の曲ページは帰属表記の詳細を http://www.matthewpablo.com/services に置いていますが、このサイトはこの作業環境から開けないため未確認です。
  一般的な表記「Music by Matthew Pablo (http://www.matthewpablo.com)」＋曲名＋CC BY 3.0 で載せています。
- Showdown の帰属表記は曲ページの指示（Attribution Instructions: "Eliot Corley from ChaosIsHarmony"）どおりです。
- CC0（Toy Soldiers）は表記不要ですが、載せています。

## 次点（取得済み・未使用。差し替え用）
| ステージ | 次点 | 作者・ライセンス | 理由 |
|---|---|---|---|
| DOWNTOWN | Eighties Action / Shiny Tech II | Kevin MacLeod, CC BY 4.0 | Voltaic の方が音量が安定（LRA 4.6）|
| ABYSSAL LAB | The Way Out / The Complex | 同 | The Way Out は 40〜90秒に長い静かな区間 |
| OLD TOWN | Hot Pursuit | 同 | |
| JUNGLE RUINS | Exotic Battle（旋律あり、ただし音量差が大きい LRA 9.5）／ Bamboo Blitz（Tsorthan Grove, CC0）| | |
| CANAL POST TOWN | Samurai（TAD, CC BY 4.0, 和太鼓＋琴。使える部分が約55秒と短い）| | |
| GIANT HOUSE | Adventures in Adventureland（Kevin MacLeod）| | |
| WOODLAND FIELD | Full On / Prelude and Action | Kevin MacLeod | |
| DUSK SCHOOL | Determination（HydroGene, CC0）| | |
| ORBITAL STATION | Mesmerizing Galaxy（打楽器なし）| Kevin MacLeod | |
| KARAKURI CASTLE | Revenge（TAD, CC BY 4.0, 和太鼓）| | |
| CRUISE LINER | Hotrock / Private Eye（Kevin MacLeod）、Blue Chase（Matthew Pablo, CC BY 3.0）| | |
| SUMMIT OBSERVATORY | Hitman（Kevin MacLeod。ループ点で拍が合う所が見つからず不採用）| | |
| MIDNIGHT FUNFAIR | Waltz of the Carnies（Kevin MacLeod）、ring master（Bobjt, CC0。原盤が音割れ気味）| | |
| FRONTIER JUNCTION | Western rock-metal song（ShggothSlave, CC0）、Neo Western / Smoking Gun（Kevin MacLeod）| | |

## 使わないと決めたもの
- Modern Dojo Battle（quantumelle）：CC-BY-SA 3.0 のため不可。
- ISAo の曲（OGA-BY 3.0）：試聴版で「完全版は有料」とあるため見送り。
- Spaghetti Western Theme（linxiaoma）：既存の映画・ゲーム音楽の影響を明記しているため見送り。
- Battle in the winter（jobromedia）：タグに既存ゲーム名があり、作風の模倣の可能性があるため見送り。
- 既存曲の編曲（Hall of the Mountain King など）は選ばない。
- freepd.com はサイト閉鎖のため使えない。

## ステージを足すとき
1. 曲をループ用に切り出し、`bgm/<名前>.mp3` に置く。
2. コードの `STAGE_BGM` 表（ステージの name → ファイル名）に1行足す。
3. この CREDITS.md の表に1行足す。
