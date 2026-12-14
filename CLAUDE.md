# CLAUDE.md

機械加工ビジュアル図鑑の静的サイト。設計者が「加工できる形」を図面に描けるように、18の加工法を動く図で見せる。`https://vizmock.com/machining/` で公開する（Cloudflare Workers）。著作権表示は「Kazuki Suzawa」（All rights reserved）。

## vizmock.com での位置

- vizmock.com はサイトごとにリポジトリと Worker を分けている。分け方の表は `ion000/vizmock` の CLAUDE.md にある。
- このリポジトリは Worker「machining」で、ダッシュボードでルート `vizmock.com/machining*` をつなぐ（ルートは同じホスト名のカスタムドメインより優先される）。
- 入り口（`vizmock.com/`）・プロフィール・共通のお問い合わせは `ion000/vizmock` が持つ。入り口の一覧・上のナビ・お問い合わせの選択肢・404 には、このサイトがすでに載っている。

## 構成

- `index.html` トップ（加工法マップ）。「加工法から探す」「形状から探す」の2つの入口。カードは分類ごとに並べ、小さなループアニメーション（SVG の SMIL）を付ける。形状のヒントの文言は script の `HINTS` にある。手で書く。
- `turning.html` 旋削のページ。手で書く。ほかの加工法のページのもとにもなる（CSS とフッターをここから写す）。
- `milling.html` ほか17ページ：各加工法のページ。`tools/` のスクリプトで作るので、手で直さない。
  - `tools/gen.py` テンプレートと SVG の部品（`T` 文字、`A` 矢印、`an`・`mv`・`rot` アニメーション、`gear_path` 歯車、`zig` ねじ山など）。CSS とフッターは `turning.html` から読み込む。
  - `tools/pages_a.py`（切削・研削・特殊加工）、`pages_b.py`（精密仕上げ・成形）、`pages_c.py`（3Dプリント・溶接・熱処理・表面処理）：ページごとの中身（動きの場面、得意・苦手な形、精度の表、幾何公差、NG→OK、図面の注記、コスト）。
  - `tools/build.py` 全ページを書き出す。前後の図鑑へのリンクは、旋削のあとに `PAGES` の順で並ぶ。
  - 中身やテンプレートを変えたら `cd tools && python3 build.py` を実行する。`turning.html` の CSS やフッターを変えたときも実行する。
- 各加工法のページは同じ7つのセクション：01 動きで見る（タブで場面を切り替え、再生・停止）、02 得意な形・苦手な形、03 精度と表面粗さの目安（熱処理は硬さ、表面処理は膜厚）、04 幾何公差との相性、05 設計 NG → OK、06 図面で決めておくこと、07 コストの目安（￥の数）。
- `og/*.jpg` SNS で共有したときの画像（1200×630、トップは `og/index.jpg`）。`cd tools && python3 gen_og.py` で作る（Chrome のヘッドレスと macOS の sips を使う）。題名・分類は各ページから、図と短い説明はトップのカードから取るので、ページを足したり題名・カードを変えたりしたら作り直す。各ページの head に canonical・og:image・`summary_large_image` を入れる（加工法のページは `tools/gen.py` のテンプレート、`index.html`・`turning.html` は手で）。
- `404.html` `vizmock.com/machining/` の下で見つからない URL の 404（`ion000/vizmock` の `public/404.html` の写し）。
- `build.sh` 公開するファイルを `dist/machining/` に並べ、`404.html` を `dist/` に置く。`wrangler.jsonc` Worker の設定。`og/` も `dist/machining/og/` に並べる。`tools/`・CLAUDE.md などは公開しない。

## 決まりごと

- ビルドなし（`build.sh` はファイルを並べるだけ）、ライブラリなし。1ページ1ファイルで、CSS と JS はページの中に書く。
- 図の色は全ページで共通：工具は青（`#2563eb`・`#1e40af`）、工作物はグレー（`#b8c0ca`）、切りくず・火花・熱はオレンジ、NG は赤、OK は緑。
- 動く図は SVG の SMIL（`animate`・`animateTransform`・`animateMotion`）で描く。場面の切り替えは `hidden` 属性を `toggleAttribute` で付け外しする（SVG 要素には `hidden` のプロパティがない）。マーカーと模様は、表示を消さない共通の `<svg>` の `defs` に置く（`display:none` の中の定義は参照できない）。
- 文字と線が重ならないように配置する。
- 精度・粗さ・硬さ・膜厚・コストの数値は一般的な目安として書き、ページでも「目安」と明記する。規格は JIS の番号で示し、表をそのまま写さない。
- UI の文言はやさしい日本語で書く。
- 上の左の「vizmock」は入り口（`/`）へ、「機械加工ビジュアル図鑑」はこのサイトのトップへのリンク。フッターのリンクは `/contact/?site=machining`・`/profile/`・`/`（`/` から始まるパス）。幾何公差ビジュアル図鑑・表面粗さNAVI へのリンクは、各ページの script の `LINKS` で決める。

## 確認

- `python3 -m http.server` で開き、Playwright で PC（幅1200）とスマホ（幅390）のスクリーンショットを撮って確認する。動きのタブは全部押して、場面が切り替わることも見る。スマホ幅で横にはみ出さない（`scrollWidth` が 390 以下）ことも確かめる。
- ページを変えたら、プレビュー（claude.ai のアーティファクト、題名「vizmock（プレビュー）」）も更新する。作り方は `ion000/kikakousa` の `tools/mkpreview.py`（このリポジトリを `machining` として同じフォルダに clone しておくと、`machining/` に並べる）。

## まだ入っていないもの

- 構造化データ・sitemap（入り口の `sitemap-top.xml` にはトップだけ載せている）。

## 載せないこと

- 会社が副業禁止なので、仕事の依頼の案内・料金・収益化に関する文言は載せない（コストの目安は加工の相対的な値段の話で、依頼の料金ではない）。広告を入れる話が出たら、就業規則の確認を先にすすめる。

## Git

- プッシュはユーザーが頼んだときだけ。
- コミットの名前は `Kazuki` / `ion000@users.noreply.github.com`。
