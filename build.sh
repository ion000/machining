#!/bin/sh
# Cloudflare（Worker「machining」）で公開するファイルを dist に並べる。ビルドはなし。
#   dist/machining/ ← 機械加工ビジュアル図鑑（index.html と各加工法のページ）
#   dist/machining/og/ ← SNS で共有したときの画像（tools/gen_og.py で作る）
#   dist/404.html   ← vizmock.com/machining/ の下で見つからない URL の 404（vizmock の 404.html の写し）
# vizmock.com/machining* だけがこの Worker に届く（ルート）。ほかの URL は入り口の Worker「vizmock」が答える。
set -e
rm -rf dist
mkdir -p dist/machining
for f in *.html; do [ "$f" = 404.html ] || cp "$f" dist/machining/; done
cp -R og dist/machining/og
cp 404.html dist/404.html
