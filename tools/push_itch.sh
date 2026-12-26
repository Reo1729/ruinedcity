#!/bin/bash
# bash tools/push_itch.sh 8.0.1 : 公開版（index.html・art・bgm・アイコン）を itch.io へ送る。
# 鍵は環境の「ネットワークの秘密情報」（api.itch.io）から通信時に付く。このファイルには鍵を書かない。
set -e
V=$1; [ -n "$V" ] || { echo "版の番号を付けて実行する 例: bash tools/push_itch.sh 8.0.1"; exit 1; }
R=$(cd "$(dirname "$0")/.."; pwd); W=${TMPDIR:-/tmp}/rc_itch; mkdir -p "$W"
[ "$(grep -c 'name="robots"' "$R/index.html")" = 0 ] || { echo "開発版が入っている。中止"; exit 1; }
if [ ! -x "$W/butler" ]; then [ -d "$W/src" ] || git clone -q --depth 1 https://github.com/itchio/butler "$W/src"; (cd "$W/src" && GOFLAGS=-mod=mod go build -o "$W/butler" .); fi
D=$(mktemp -d "$W/site.XXXX")
cp -r "$R"/{index.html,art,bgm,icon-180.png,icon-192.png,icon-512.png,manifest.webmanifest,og.jpg} "$D/"
BUTLER_API_KEY=proxy-injected "$W/butler" push --noprogress --if-changed --userversion="$V" "$D" reo1729/ruined-city:html
