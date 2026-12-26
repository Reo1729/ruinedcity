# BGM クレジット（ステージ・ロビー・勝敗の曲）

`bgm/` フォルダの MP3 と、その出典・ライセンスです。
ゲーム内では「設定 → BGMクレジット」に同じ内容が出ます（コードの `STAGE_BGM`・`LOBBY_BGM`・`END_BGM` 表から自動で作る）。
取得日：2026-12-18（極地の前線基地の曲は 2026-12-19、夢見の回廊の曲と、地下鉄の終着駅・雨の夜市と港・閉園した遊園地・雲上の浮島庭園・火山の採掘場の曲は 2026-12-20、勝敗の曲は 2026-12-26）。各曲は「ループ再生用に一部を切り出し、つなぎ目を約1秒クロスフェード、音量をそろえ（基本 -16 LUFS。ゲーム内の中域カット後に揃うよう、
巨人の家 -15、荒野の駅町 -14.7、低音が強く頭打ちが深くなる堀割の宿場町のみ -17）、44.1kHz ステレオ 128kbps の MP3 に変換」しています（＝改変あり。CC BY の「変更した旨の表示」）。
夢見の回廊の曲だけは、これに加えて音そのものを加工しています（下の「夢見の回廊の曲の加工」）。

## ライセンスの確認方法
- **incompetech.com（Kevin MacLeod）**：公式のライセンスページ（https://incompetech.com/music/royalty-free/licenses/ ）の
  クレジット生成文で **Creative Commons: By Attribution 4.0**（http://creativecommons.org/licenses/by/4.0/ ）を確認。
  推奨表記：`"曲名" Kevin MacLeod (incompetech.com) / Licensed under Creative Commons: By Attribution 4.0 License / http://creativecommons.org/licenses/by/4.0/`
  曲のページ：`https://incompetech.com/music/royalty-free/index.html?isrc=<ISRC>`（公式カタログ pieces.json の ISRC）
- **opengameart.org**：各曲ページのライセンス欄を取得して確認。

## 使っている曲（24曲：ステージ20・ロビー1・勝敗3）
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
| POLAR OUTPOST 極地の前線基地（新） | polar_outpost.mp3 | The Complex | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1300025 | 115.39–244.62 | 129.2 s |
| FRONTIER JUNCTION 荒野の駅町（新） | frontier_junction.mp3 | Showdown（Battle の部分） | Eliot Corley（ChaosIsHarmony、OGA名 el-corleo） | CC BY 3.0 | https://opengameart.org/content/showdown | 2.19–60.99（Showdown - Battle.mp3）| 58.8 s |
| LUCID HALLS 夢見の回廊（曲を変更） | dream_corridor.mp3 | Forgotten Lullaby（Loop 版。同じ曲の Music Box Loop を重ねて加工） | Mega Pixel Music Lab（megapixelmusiclab.com） | CC BY 4.0 | https://opengameart.org/content/forgotten-lullaby | 0.00–114.63（Forgotten Lullaby Loop.wav、16小節×4周）＋ Forgotten Lullaby Music Box Loop.mp3 | 117.6 s |
| SUBWAY TERMINUS 地下鉄の終着駅（新） | subway_terminus.mp3 | Exit the Premises | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1500029 | 8.79–123.17 | 114.4 s |
| RAIN MARKET 雨の夜市と港（新） | rain_market.mp3 | Samurai Nights（Demo） | Majadroid | CC BY 4.0 | https://opengameart.org/content/samurai-nights | 1.73–60.01（Samurai-Nights-Demo.mp3）| 58.3 s |
| DUSKLAND PARK 閉園した遊園地（新） | duskland_park.mp3 | Overriding Concern | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100122 | 21.76–165.76 | 144.0 s |
| SKY GARDENS 雲上の浮島庭園（新） | sky_gardens.mp3 | Predynastic Dawn | Bobjt | CC0 | https://opengameart.org/content/predynastic-dawn | 2.54–114.27 | 111.7 s |
| EMBER MINE 火山の採掘場（新） | ember_mine.mp3 | Tower of Lava（第1部「Tower of Lava」0:00–7:10 の中から） | Mega Pixel Music Lab（megapixelmusiclab.com） | CC BY 4.0 | https://opengameart.org/content/tower-of-lava | 97.85–230.44（Tower of Lava.mp3）| 132.6 s |
| ロビー（メニュー） | lobby.mp3 | Hypnothis | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100634 | 51.56–161.27（105 BPM・48小節）| 109.7 s |
| 勝利 | end_victory.mp3 | Beyond The Clouds (Theme for Modern Broadcast) | Matthew Pablo（http://www.matthewpablo.com） | CC BY 3.0 | https://opengameart.org/content/beyond-the-clouds-orchestral-theme | 0.03–41.07 | 34.9 s（6.27 秒から先をくり返す）|
| 敗北 | end_defeat.mp3 | Death of Kings | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100876 | 0.96–40.00 | 32.0 s（7.76 秒から先をくり返す）|
| バトルロイヤル・トーナメントの優勝 | end_grand.mp3 | Long Road Ahead | Kevin MacLeod | CC BY 4.0 | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100588 | 101.75–135.60 | 33.9 s |
| ラウンドを取った時 | round_won.mp3 | （勝利の曲と同じ） | Matthew Pablo | CC BY 3.0 | 上と同じ | 0.03–2.86 | くり返しなし（4.4 秒）|
| ラウンドを落とした時 | round_lost.mp3 | （敗北の曲と同じ） | Kevin MacLeod | CC BY 4.0 | 上と同じ | 0.98–3.52 | くり返しなし（4.4 秒）|

ライセンス本文：CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ ／ CC BY 3.0 https://creativecommons.org/licenses/by/3.0/ ／ CC0 https://creativecommons.org/publicdomain/zero/1.0/

### 注意
- Matthew Pablo の曲ページは帰属表記の詳細を http://www.matthewpablo.com/services に置いていますが、このサイトはこの作業環境から開けないため未確認です。
  一般的な表記「Music by Matthew Pablo (http://www.matthewpablo.com)」＋曲名＋CC BY 3.0 で載せています。
- Showdown の帰属表記は曲ページの指示（Attribution Instructions: "Eliot Corley from ChaosIsHarmony"）どおりです。
- CC0（Toy Soldiers）は表記不要ですが、載せています。
- Forgotten Lullaby は曲ページで CC-BY 3.0／CC-BY 4.0／CC-BY-SA 3.0／CC-BY-SA 4.0 の4つから選べる形で公開されています。このゲームでは **CC BY 4.0** を選んで使っています（CC-BY-SA の条件は受けません）。
  帰属表記は曲ページの Copyright/Attribution Notice のとおり「Music by Mega Pixel Music Lab megapixelmusiclab.com」です（2026-12-20 に曲ページで確認）。
- The Complex・Overcast も他の Kevin MacLeod の曲と同じく、公式ライセンスページのクレジット生成文（Creative Commons: By Attribution 4.0）を 2026-12-19 に再確認し、ISRC は公式カタログ（pieces.json）の値です。
- Samurai Nights は曲ページで CC-BY 4.0／CC-BY 3.0／OGA-BY 3.0 から選べる形で公開されています。このゲームでは **CC BY 4.0** を選び、作者名 Majadroid で表記しています（曲ページに特別な帰属表記の指示はありません）。
- Tower of Lava は CC-BY 3.0／4.0／CC-BY-SA 3.0／4.0 から選べる形です。**CC BY 4.0** を選び、Forgotten Lullaby と同じ作者表記にしています。
- Predynastic Dawn は CC0（曲ページの Attribution Notice は「None needed; 'bobjt' if you'd like」）。表記不要ですが載せています。
- Exit the Premises・Overriding Concern も公式ライセンスページのクレジット生成文（CC BY 4.0）と公式カタログ pieces.json の ISRC で確認しました（2026-12-20）。

### 曲の選び方（新ステージ分）
- **地下鉄の終着駅**：深夜の地下ホームと線路の戦い。シンセと打楽器で前へ進む Exit the Premises（作者の説明の雰囲気は Driving, Intense。128 BPM）。夜の大都会（Voltaic）や廃工場（In a Heartbeat）とは別の、80〜90年代風シンセの手ざわりです。
- **雨の夜市と港**：架空のアジアの港町なので、二胡など中国の伝統楽器で作られた戦闘曲 Samurai Nights（曲ページのタグ asian / chinese / fighting）。絡繰城（Blackmoor Ninjas、和風のオーケストラ）とは楽器も手ざわりも違います。
- **閉園した遊園地**：夕暮れの閉園後の遊園地。作者の説明が「遊園地の録音から始まり、シンセとチューブラーベル・グロッケンが加わる」、雰囲気が Unnerving, Dark, Suspenseful の Overriding Concern。拍が一定（120 BPM）で戦闘の流れも保てます。最初の候補 Waltz of the Carnies は3拍子のつなぎ目が合わず、ループの継ぎ目に約0.2秒のずれが残ったため外しました。
- **雲上の浮島庭園**：架空の古代文明の空の庭。作者の説明が「王朝より前の、失われた技術を持つ古代文明」をイメージした曲で、タグが epic / mysterious / harp / Fantasy の Predynastic Dawn（CC0）。
- **火山の採掘場**：溶岩の川と精錬所。曲ページのタグが lava / fire / factory / Battle の Tower of Lava の第1部から、打楽器とシンセが続く区間を372拍ぶん切り出しました。
- **極地の前線基地**：南極の雪原に建つ鉄の基地で、屋内戦が中心。前の「雪山の天文台」で使っていた Darkling（弦と木管のオーケストラ）から、機械的な電子音と打楽器で進む暗めの曲 The Complex（作者の説明は「Mechanistic, electronic and organic」）に替えました。鉄の基地の無機質さと、孤立した基地の不穏さに合わせています。廃工場（In a Heartbeat。硬いインダストリアル・ダンス）とは別の手ざわりです。曲の盛り上がった後半を使い、途中に一度だけ音数が減る区間（約15秒）があります。
- **夢見の回廊**（ドリームコア）：「夢の中で、昔の存在しない記憶を見ているような、少し不気味で不思議な曲」に寄せて、前の Overcast（夢っぽいディスコ）から Forgotten Lullaby に替えました。
  曲ページのタグが nostalgia / forgotten past / lo-fi / decay / lullaby / music box で、作者の説明も「懐かしい感じがしたので、それを強める音作りをした」。
  元からこもった音（4 kHz より上がほぼない）で、ドラムとベースが一定の拍（134 BPM）で鳴り続けるので、戦闘の流れも保てます。
  原曲は「シンセ→ハーディ・ガーディ→オルゴール」と旋律の楽器が替わり、オルゴールの部分は打楽器が抜けて静かになる（約30秒、-8〜-14 dB）ため、
  打楽器が続くシンセの部分（16小節×4周）を使い、作者が配っている同じ曲のオルゴールだけの音源（Music Box Loop）を上に重ねました。
- **荒野の駅町**：西部劇の町に作り直しても Showdown のままです。曲ページのタグが western / old west / showdown / Battle で、決闘の戦闘曲として作られています。ほかの西部劇の曲（下の次点）も、どれも使える長さが1分前後で Showdown と変わりません。

### ロビーの曲
- **ロビー**：仲間と集まって出撃を待つ場所なので、作者の説明が「Sweet chill electronic piece」、雰囲気が Calming, Grooving, Relaxed の Hypnothis。
  48小節（105 BPM）をつなぎ目なしでループ。ゲーム内ではステージ曲より約 4 dB 小さく流す（`LOBBY_BGM` の `v`）。出典・ISRC は公式カタログ pieces.json で確認（2026-12-23）。

### 勝敗の曲
- **勝利**：曲ページのタグが orchestral / bright / hero / heroic の Beyond The Clouds。明るい長調のオーケストラ。
- **敗北**：作者の説明が「金管による、深く豊かな追悼の曲」、雰囲気が Dark, Epic, Somber の Death of Kings。重いが、おどけた感じはない。
- **優勝**：雰囲気が Epic で、作者の説明が「最後の3分の1は長調の勝ちどき」の Long Road Ahead から、その部分だけ。
- 加工（CC BY の「変更した旨の表示」）：上の秒数を切り出し、出だしに**プログラムで作った音**（ティンパニ風の太鼓とシンバル、敗北は低い太鼓と角笛風の和音）を重ねた。
  ラウンドの2曲は短く切って余韻（残響）を付けた。44.1 kHz ステレオ 128 kbps の MP3。
- 音量（ファイル単体）：勝利 -15.5、敗北 -17.5、優勝 -15.0、ラウンド -17 / -19 LUFS。
- くり返しの位置は `END_BGM` 表の `lp`（秒）。曲を差し替えたら必ず書き直す。
- 選考で外した曲：Heroic Age（Kevin MacLeod。勝利にしては短調）、CC BY-SA の曲（このゲームでは使えない）。

## 次点（取得済み・未使用。差し替え用）
| ステージ | 次点 | 作者・ライセンス | 理由 |
|---|---|---|---|
| DUSKLAND PARK | Waltz of the Carnies | Kevin MacLeod, CC BY 4.0 | 3拍子で継ぎ目の拍がそろわない（約0.15〜0.22秒ずれる）|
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
| POLAR OUTPOST | Darkling（前に雪山の天文台で使用）／ Cephalopod・Club Diver（廃工場の曲と似た硬いインダストリアル系）／ Industrial Cinematic（途中に長い静かな区間）| Kevin MacLeod, CC BY 4.0 | |
| FRONTIER JUNCTION | Western rock-metal song（ShggothSlave, CC0）、Neo Western / Smoking Gun（Kevin MacLeod）、Tequila Starter（Macro, CC BY 4.0, 65秒）、The Cowboy's Theme（Umplix, CC0, 使える部分が約55秒）| | |
| LUCID HALLS | Overcast（Kevin MacLeod, CC BY 4.0。前に使っていた曲。夢っぽいがディスコで、ドリームコアらしさが弱い）、Gone Beyond（Kevin MacLeod。オルゴール＋合唱で一番近い雰囲気だが打楽器とベースがない）、Darkest Child（Kevin MacLeod。チェレスタ。ホラー寄りで、2分目に音が減る）、Confused State（Kevin MacLeod。マリンバ。音量差が大きい LRA 8.2）、Dream Catcher（Kevin MacLeod。ローファイ・トラップ。低音が7割で足音を邪魔しやすい）、Music Box Monster（FoxSynergy, CC BY 3.0。冒頭34秒が静かで、低音が9割）、Unwritten Return（Kevin MacLeod。夢っぽく不穏だが 80 BPM で戦闘には勢いが弱い）、Old Mirrors（Tausdei, CC BY 4.0。逆再生の音が夢らしいが冒頭が静か）、Experimental Synth Beats（vandalorum, CC BY 4.0）、Free Surreal/Dream Music Pack（tricksntraps, CC0。低音ばかりで中高域が薄い）| | |

## 使わないと決めたもの
- Modern Dojo Battle（quantumelle）：CC-BY-SA 3.0 のため不可。
- ISAo の曲（OGA-BY 3.0）：試聴版で「完全版は有料」とあるため見送り。
- Spaghetti Western Theme（linxiaoma）：既存の映画・ゲーム音楽の影響を明記しているため見送り。
- Battle in the winter（jobromedia）：タグに既存ゲーム名があり、作風の模倣の可能性があるため見送り。
- 既存曲の編曲（Hall of the Mountain King など）は選ばない。
- Brain Dance（Kevin MacLeod）：曲の説明文が既存ゲームの世界観の用語で書かれているため見送り。
- A Night on the Ice（Umplix）・Eyeless（Never Sleep）・Blueberries（Viktor Kraus）：タグや説明に既存ゲーム名があり、作風の模倣の可能性があるため見送り。
- freepd.com はサイト閉鎖のため使えない。

## 夢見の回廊の曲の加工（dream_corridor.mp3）
CC BY の「変更した旨の表示」として、何をしたかを書きます。ループ全体を1周の輪として計算しているので、つなぎ目は加工の前後とも切れ目がありません。
1. 切り出し：Forgotten Lullaby Loop.wav の 0.00〜114.63 秒（134 BPM・16小節×4周）。最後の1秒を頭に約1秒クロスフェード。
2. 重ね：同じ曲の Music Box Loop.mp3（オルゴールだけ）を各周に拍をそろえて重ねる。下地と和音が合う小節だけに入れ（1・2周目は全部、3周目は前半6小節、4周目は最後の4小節）、ほかの小節では止めて残響だけ残す。下地より約7 LU 小さく。
3. オルゴールの加工：ゆっくりの音程のゆれ（0.27 Hz・±22セント）と細かいゆれ（3.9 Hz・±5セント）、長い残響（約4.5秒）、音の前にふくらむ逆再生の残響、250 Hz〜6.5 kHz に帯域を絞る。
4. 全体に薄い残響（約3.2秒、下地より約10.5 LU 小さく、200 Hz より下は足さない）。
5. 古いテープの質感：音程のゆれ（0.43 Hz・±10セント、0.087 Hz・±6セント、5.7 Hz・±1.2セント）、7.5 kHz より上を少し落とし、28 Hz より下を切る。
6. テープを少し遅く回したように、速さと音程をいっしょに 2.5% 下げる（約 -44 セント、134 → 約 130.7 BPM）。
7. ごく薄いテープのヒス（1.2〜6 kHz、音楽より約36 dB 小さい）。
8. 音量：ゲーム内の中域カット（1 kHz -4 dB）をかけた状態で、ほかのステージ曲の中央値（-17.0 LUFS）にそろえる（ファイル単体では -15.5 LUFS、最大 -2.7 dBFS）。44.1 kHz ステレオ 128 kbps の MP3。

## ステージを足すとき
1. 曲をループ用に切り出し、`bgm/<名前>.mp3` に置く。
2. コードの `STAGE_BGM` 表（ステージの name → ファイル名）に1行足す。
3. この CREDITS.md の表に1行足す。
