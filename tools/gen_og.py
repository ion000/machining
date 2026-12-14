# 機械加工ビジュアル図鑑  © 2026 Kazuki Suzawa. All rights reserved.
# SNS で共有したときの画像（OGP 画像、1200×630）を、Chrome（ヘッドレス）で作る。macOS 用（JPEG にするのに sips を使う）。
# 出力：og/<ページ名>.jpg（トップは og/index.jpg）。題名と分類は各ページから、図と短い説明はトップのカードから取る。
# 使い方：cd tools && python3 gen_og.py   （Chrome の場所が違うときは環境変数 CHROME で渡す）
import os, re, subprocess, tempfile, html as H

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
OUT = os.path.join(R, "og")
K = "機械加工ビジュアル図鑑"

# トップの図（vizmock の入り口と同じ、エンドミルで削るアイコン）
TOP_ART = ('<svg viewBox="0 0 64 64" width="360" height="360"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
           '<stop offset="0" stop-color="#6b7c90"/><stop offset="1" stop-color="#26313f"/></linearGradient></defs>'
           '<rect width="64" height="64" rx="15" fill="url(#g)"/><path d="M7 43H24V50H40V43H57V57H7Z" fill="#fff"/>'
           '<rect x="26" y="6" width="12" height="9" rx="2" fill="#fff" fill-opacity=".5"/><rect x="27.5" y="15" width="9" height="35" rx="1" fill="#ffb547"/>'
           '<path d="M27.5 21.5L36.5 17.5M27.5 28.5L36.5 24.5M27.5 35.5L36.5 31.5M27.5 42.5L36.5 38.5" stroke="#26313f" stroke-opacity=".55" stroke-width="1.8"/>'
           '<path d="M21 11.5C17 13.5 19 16 24 16.5M43 16.5C47.5 15.8 48 13 44 11" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/><path d="M44.5 8.6L42.6 12.6L47 12.4Z" fill="#fff"/>'
           '<path d="M41 44C43 39 47 41 46 36M44 48C49 46 51 49 54 44" fill="none" stroke="#ffb547" stroke-width="2.2" stroke-linecap="round"/></svg>')

def page(kicker, title, sub, art, tile=True, small=False):
    a = (f'<div class="a">{art}</div>' if tile else f'<div class="a2">{art}</div>')
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@500;700;900&display=block" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0}}html,body{{overflow:hidden}}body{{position:relative;width:1200px;height:630px;font-family:"Zen Kaku Gothic New",sans-serif;background:linear-gradient(135deg,#55667a,#1f2a37);color:#fff;display:grid;grid-template-columns:minmax(0,1fr) 360px;align-items:center;gap:40px;padding:72px}}
.k{{font-size:28px;font-weight:700;opacity:.8;margin-bottom:22px}}.t{{font-size:{64 if small else 84}px;font-weight:900;line-height:1.12;letter-spacing:-.01em}}.s{{font-size:30px;font-weight:500;margin-top:26px;opacity:.92;line-height:1.5;max-width:15em}}
.u{{position:absolute;left:72px;bottom:46px;font-size:24px;font-weight:700;opacity:.75}}
.a{{width:360px;height:360px;border-radius:64px;background:#eef1f5;display:grid;place-items:center;box-shadow:0 20px 50px rgba(0,0,0,.3);overflow:hidden}}.a svg{{width:340px;height:auto}}
.a2 svg{{display:block;border-radius:80px;box-shadow:0 20px 50px rgba(0,0,0,.3)}}</style></head>
<body><div><div class="k">{kicker}</div><div class="t">{title}</div><div class="s">{sub}</div></div>{a}<div class="u">vizmock.com</div></body></html>'''

def shot(doc, out):
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "og.html"); png = os.path.join(d, "og.png")
        open(f, "w", encoding="utf-8").write(doc)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--window-size=1200,630", "--virtual-time-budget=6000", f"--screenshot={png}", "file://" + f],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "88", png, "--out", out],
                       check=True, stdout=subprocess.DEVNULL)

idx = open(os.path.join(R, "index.html"), encoding="utf-8").read()
# トップのカードの図（href ごと）
figs = dict(re.findall(r'<a class="card" href="([^"]+)"[^>]*>\s*<div class="card-fig">\s*(<svg.*?</svg>)', idx, re.S))
# トップのカードの短い説明（href ごと）
subs = dict(re.findall(r'<a class="card" href="([^"]+)".*?<div class="card-body">.*?<p>(.*?)</p>', idx, re.S))

os.makedirs(OUT, exist_ok=True)
shot(page("vizmock ｜ 図鑑", "機械加工<br>ビジュアル図鑑", "18の加工法を、動く図で。<br>加工できる形を図面に描くために", TOP_ART, tile=False, small=True), os.path.join(OUT, "index.jpg"))
print("og/index.jpg")
for f in sorted(os.listdir(R)):
    if not f.endswith(".html") or f in ("index.html", "404.html"):
        continue
    s = open(os.path.join(R, f), encoding="utf-8").read()
    name = re.search(r"<title>([^｜<]+)｜", s).group(1)
    cat = re.search(r'<p class="crumb">.*?／\s*([^<]+?)\s*</p>', s, re.S).group(1)
    art = figs[f].replace('aria-hidden="true"', '')
    slug = f[:-5]
    shot(page(f"{K} ｜ {H.escape(cat)}", H.escape(name), H.escape(subs[f]) + "。", art, small=len(name) > 7), os.path.join(OUT, slug + ".jpg"))
    print(f"og/{slug}.jpg")
