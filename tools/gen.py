# 機械加工ビジュアル図鑑：ページ生成スクリプト
import json, math, re, html as H

import os
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(_ROOT, "turning.html")
OUT = _ROOT + "/"

WORK, WORKS, TOOL, TOOLD, DARK = "#b8c0ca", "#8a94a0", "#2563eb", "#1e40af", "#4b5563"
CHIP, HOT, BG, NG, OK, INK, SUB, FIG = "#d97706", "#f97316", "#f9fafb", "#d93025", "#15803d", "#1c2330", "#5b6472", "#eef1f5"

# ---------- SVG helpers ----------
def T(x, y, s, c=INK, fs=13, a="start", fw=None):
    w = f' font-weight="{fw}"' if fw else ""
    return f'<text x="{x}" y="{y}" font-size="{fs}" fill="{c}" text-anchor="{a}"{w}>{s}</text>'

def A(x1, y1, x2, y2, c="tool", w=2.5, extra=""):
    col = {"tool": TOOL, "ink": INK, "ng": NG, "ok": OK}[c]
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" marker-end="url(#ah-{c})" {extra}/>'

def an(attr, values, dur, kt=None, begin=None, calc=None):
    k = f' keyTimes="{kt}"' if kt else ""
    b = f' begin="{begin}"' if begin else ""
    c = f' calcMode="{calc}"' if calc else ""
    return f'<animate attributeName="{attr}" values="{values}" dur="{dur}"{k}{b}{c} repeatCount="indefinite"/>'

def mv(values, dur, kt=None, calc=None):
    k = f' keyTimes="{kt}"' if kt else ""
    c = f' calcMode="{calc}"' if calc else ""
    return f'<animateTransform attributeName="transform" type="translate" values="{values}" dur="{dur}"{k}{c} repeatCount="indefinite"/>'

def rot(cx, cy, dur, rev=False):
    a, b = (360, 0) if rev else (0, 360)
    return f'<animateTransform attributeName="transform" type="rotate" from="{a} {cx} {cy}" to="{b} {cx} {cy}" dur="{dur}" repeatCount="indefinite"/>'

def gear_path(cx, cy, R, h, n):
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n; w = 2 * math.pi / n
        for da, r in [(-.32 * w, R), (-.18 * w, R + h), (.18 * w, R + h), (.32 * w, R)]:
            pts.append(f"{cx + r * math.cos(a + da):.1f},{cy + r * math.sin(a + da):.1f}")
    return "M" + " L".join(pts) + " Z"

def zig(x0, x1, y0, y1, p):
    """x0→x1 へ山谷を交互に並べた点列（y0=山, y1=谷）"""
    pts, x, i = [], x0, 0
    step = p / 2 if x1 > x0 else -p / 2
    while (x <= x1 if x1 > x0 else x >= x1):
        pts.append(f"{x:.1f},{y0 if i % 2 == 0 else y1}")
        x += step; i += 1
    return " ".join(pts)

def sparks(x, y, n=3, dur=".25s", c=CHIP):
    out = []
    for i in range(n):
        ang = -150 + i * (120 / max(n - 1, 1))
        dx, dy = 16 * math.cos(math.radians(ang)), 16 * math.sin(math.radians(ang))
        out.append(f'<line x1="{x}" y1="{y}" x2="{x+dx:.1f}" y2="{y+dy:.1f}" stroke="{c}" stroke-width="2" stroke-linecap="round">{an("opacity","1;0;1",dur,begin=f"-{i*0.08:.2f}s")}</line>')
    return "".join(out)

# ---------- page template ----------
_src = open(SRC, encoding="utf-8").read()
BASE_CSS = _src[_src.index("<style>") + 7:_src.index("</style>")]
EXTRA_CSS = """
.scene{display:block;width:100%;height:auto;background:#f9fafb}
.scene[hidden]{display:none}
.extra{margin:14px 0 0}
.hero h1 ruby rt{font-size:.3em;letter-spacing:.1em}
.hero .eyebrow{margin-bottom:6px}
@media (max-width:760px){.yen-table td:first-child{white-space:normal}}
"""
FOOTER = _src[_src.index('<footer class="site-foot">'):_src.index("</footer>") + 9]

DEFS = f"""<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<marker id="ah-tool" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 Z" fill="{TOOL}"/></marker>
<marker id="ah-ink" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 Z" fill="{INK}"/></marker>
<marker id="ah-ng" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 Z" fill="{NG}"/></marker>
<marker id="ah-ok" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 Z" fill="{OK}"/></marker>
<pattern id="xh" width="8" height="8" patternUnits="userSpaceOnUse"><path d="M0,0 L8,8 M8,0 L0,8" stroke="#6b7480" stroke-width=".8"/></pattern>
<pattern id="sand" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#d8c7a3"/><circle cx="2" cy="2" r=".9" fill="#b9a47c"/><circle cx="5" cy="4.5" r=".7" fill="#c6b28a"/></pattern>
<pattern id="powder" width="5" height="5" patternUnits="userSpaceOnUse"><rect width="5" height="5" fill="#d6dbe1"/><circle cx="2.5" cy="2.5" r="1" fill="#aab3bd"/></pattern>
</defs></svg>"""

MARK = {"good": ("good", "○"), "so": ("so", "△"), "bad": ("bad", "×")}
LV = {"good": ("good", "得意"), "so": ("so", "注意")}

def yen(v, plus=0):
    p = f' data-plus="{plus}"' if plus else ""
    return f'<span class="yen" data-v="{v}"{p}></span>'

def plain(t):
    return re.sub(r"<rt>.*?</rt>|<[^>]+>", "", t)

def build(P, prev, nxt):
    e = H.escape
    modes_btn = "".join(
        f'<button role="tab" data-mode="{m["id"]}" aria-selected="{"true" if i==0 else "false"}">{m["name"]}</button>'
        for i, m in enumerate(P["modes"]))
    scenes = "".join(
        f'<svg class="scene" data-mode="{m["id"]}" viewBox="0 0 800 340" role="img" aria-label="{m["name"]}のアニメーション"{" hidden" if i else ""}>{m["svg"]}</svg>'
        for i, m in enumerate(P["modes"]))
    mdata = {m["id"]: {"name": m["name"], "text": m["text"], "point": m["point"]} for m in P["modes"]}
    terms = "".join(f"<span><b>{a}</b> {b}</span>" for a, b in P.get("terms", []))
    terms_html = f'<div class="terms">{terms}</div>' if terms else ""
    facts = "".join(f'<div><dt><b>{ja}</b> / {en}</dt><dd>{dd}</dd></div>' for ja, en, dd in P["facts"])
    shapes = "".join(
        f'<div class="shape"><span class="mark {MARK[k][0]}">{MARK[k][1]}</span><svg viewBox="0 0 120 60">{ic}</svg><h3>{t}</h3><p>{d}</p></div>'
        for k, t, d, ic in P["shapes"])
    acc = P["acc"]
    thead = "".join(f"<th>{h}</th>" for h in acc["head"])
    rows = "".join("<tr>" + "".join(
        f'<td{" class=num" if j and acc.get("num", True) else ""}>{c}</td>' for j, c in enumerate(r)) + "</tr>" for r in acc["rows"])
    acc_side = acc.get("side", "")
    acc_block = (f'<div class="two"><div><table><thead><tr>{thead}</tr></thead><tbody>{rows}</tbody></table><p class="note">{acc["note"]}</p></div>{acc_side}</div>'
                 if acc_side else
                 f'<table><thead><tr>{thead}</tr></thead><tbody>{rows}</tbody></table><p class="note">{acc["note"]}</p>')
    gdt = "".join(f'<div class="item"><h3>{t} <span class="lv {LV[k][0]}">{LV[k][1]}</span></h3><p>{d}</p></div>' for t, k, d in P["gdt"])
    ngok = "".join(f'''<div class="card" data-cmp>
        <div class="head"><h3>{c["title"]}</h3><div class="tog"><button class="ng" aria-pressed="true">NG</button><button class="okb" aria-pressed="false">OK</button></div></div>
        <svg viewBox="0 0 300 150"><g class="v-ng">{c["ng"]}</g><g class="v-ok">{c["ok"]}</g></svg>
        <div class="cap"><span class="v-ng">{c["ngc"]}</span><span class="v-ok">{c["okc"]}</span></div></div>''' for c in P["ngok"])
    checks = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in P["checks"])
    notes = "".join(f'<li>{a}<span class="why">← {b}</span></li>' for a, b in P["notes"])
    lot = "".join(f"<tr><td>{a}</td><td>{yen(v)}</td><td>{d}</td></tr>" for a, v, d in P["cost"]["lot"])
    fac = "".join(f"<tr><td>{a}</td><td>{yen(v, p)}</td><td>{d}</td></tr>" for a, v, p, d in P["cost"]["factors"])
    lot_title = P["cost"].get("lot_title", "個数で1個あたりの値段が変わる")
    prev_html = f'<a href="{prev[0]}"><small>← 前の図鑑</small>{prev[1]}</a>'
    next_html = f'<a href="{nxt[0]}"><small>次の図鑑 →</small>{nxt[1]}</a>' if nxt else '<a href="index.html"><small>一覧へ戻る →</small>加工法マップ</a>'
    links = P.get("links", "")

    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{plain(P["title"])}｜機械加工ビジュアル図鑑｜vizmock</title>
<meta name="description" content="{e(P["desc"])}">
<link rel="canonical" href="https://vizmock.com/machining/{P["slug"]}">
<meta property="og:type" content="article">
<meta property="og:title" content="{plain(P["title"])}｜機械加工ビジュアル図鑑｜vizmock">
<meta property="og:description" content="{e(P["desc"])}">
<meta property="og:url" content="https://vizmock.com/machining/{P["slug"]}">
<meta property="og:image" content="https://vizmock.com/machining/og/{P["slug"]}.jpg">
<meta property="og:locale" content="ja_JP">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>{BASE_CSS}{EXTRA_CSS}</style>
</head>
<body>
{DEFS}
<header class="site">
  <div class="wrap">
    <span class="brand"><a class="vz" href="/" aria-label="vizmock のトップへ">viz<b>mock</b></a><span class="gsep">/</span><a href="index.html">機械加工ビジュアル図鑑</a></span>
    <nav class="toc">
      <a href="#motion">動き</a><a href="#shapes">得意・苦手</a><a href="#accuracy">{P.get("acc_toc","精度・粗さ")}</a><a href="#gdt">幾何公差</a><a href="#ngok">NG→OK</a><a href="#drawing">図面指示</a><a href="#cost">コスト</a>
    </nav>
  </div>
</header>

<main class="wrap">
  <p class="crumb"><a href="index.html">← 加工法マップ</a> ／ {P["cat"]}</p>

  <section class="hero">
    <div class="eyebrow">{P["en"]}</div>
    <h1>{P["title"]}<small>{P["sub"]}</small></h1>
    <p class="lead">{P["lead"]}</p>
    <dl class="facts">{facts}</dl>
  </section>

  <section class="block" id="motion">
    <div class="sec-head"><span class="no">01</span><h2>動きで見る</h2><span class="en">MOTION</span></div>
    <div class="panel stage-wrap">
      <div class="modes" role="tablist" id="modes">{modes_btn}<span class="spacer"></span><button class="btn" id="play" aria-label="一時停止">❚❚ 停止</button></div>
      <div id="scenes">{scenes}</div>
      <div class="mode-desc">
        <div><h3 id="mName"></h3><p id="mText"></p></div>
        <div><div class="pt-label">設計のポイント</div><p id="mPoint"></p></div>
      </div>
      {terms_html}
    </div>
  </section>

  <section class="block" id="shapes">
    <div class="sec-head"><span class="no">02</span><h2>{P.get("shapes_title","得意な形・苦手な形")}</h2><span class="en">GOOD / BAD SHAPES</span></div>
    <div class="shapes">{shapes}</div>
  </section>

  <section class="block" id="accuracy">
    <div class="sec-head"><span class="no">03</span><h2>{acc["title"]}</h2><span class="en">{acc.get("en","ACCURACY")}</span></div>
    {acc_block}
  </section>

  <section class="block" id="gdt">
    <div class="sec-head"><span class="no">04</span><h2>幾何公差との相性</h2><span class="en">GD&amp;T</span></div>
    <div class="gdt">{gdt}</div>
    <p class="note">幾何公差の意味と図示方法は <a class="js-link-kikakousa" href="#">幾何公差ビジュアル図鑑</a> へ。{links}</p>
  </section>

  <section class="block" id="ngok">
    <div class="sec-head"><span class="no">05</span><h2>設計 NG → OK</h2><span class="en">DESIGN FOR MANUFACTURING</span></div>
    <div class="cmp">{ngok}</div>
  </section>

  <section class="block" id="drawing">
    <div class="sec-head"><span class="no">06</span><h2>図面で決めておくこと</h2><span class="en">DRAWING NOTES</span></div>
    <div class="notes">
      <ul class="check">{checks}</ul>
      <div class="titleblock"><div class="tb-h">{P.get("notes_title","注記の例")}</div><ol>{notes}</ol></div>
    </div>
  </section>

  <section class="block" id="cost">
    <div class="sec-head"><span class="no">07</span><h2>コストの目安</h2><span class="en">COST</span></div>
    <p class="note" style="margin-top:0">￥の数はコストの相対的な目安です（多いほど高い）。{P["cost"]["example"]}を例にしています。右の表の<span style="color:var(--ng);font-weight:700">赤い￥</span>は、その指示で増える分です。</p>
    <div class="cost-grid">
      <div class="panel cost-card"><h3>{lot_title}</h3><table class="yen-table">{lot}</table></div>
      <div class="panel cost-card"><h3>図面の指示で値段が上がるもの</h3><table class="yen-table">{fac}</table></div>
    </div>
    <p class="note">{P["cost"]["note"]}</p>
  </section>

  <nav class="next">{prev_html}{next_html}</nav>
</main>

{FOOTER}

<script>
const LINKS = {{ kikakousa:"https://vizmock.com/kikakousa/", arasa:"https://vizmock.com/arasa/" }};
document.querySelectorAll(".js-link-kikakousa").forEach(a=>a.href=LINKS.kikakousa);
document.querySelectorAll(".js-link-arasa").forEach(a=>a.href=LINKS.arasa);

// 01 動き：モード切り替えと再生・停止（SVGのSMILアニメーション）
const MODES = {json.dumps(mdata, ensure_ascii=False)};
const scenes=[...document.querySelectorAll("#scenes .scene")];
const playBtn=document.getElementById("play");
let playing=!window.matchMedia("(prefers-reduced-motion: reduce)").matches;
function applyPlay(){{scenes.forEach(s=>{{try{{playing?s.unpauseAnimations():s.pauseAnimations();}}catch(e){{}}}});
  playBtn.textContent=playing?"❚❚ 停止":"▶ 再生";playBtn.setAttribute("aria-label",playing?"一時停止":"再生");}}
playBtn.onclick=()=>{{playing=!playing;applyPlay();}};
function setMode(id){{
  document.querySelectorAll("#modes [data-mode]").forEach(b=>b.setAttribute("aria-selected",String(b.dataset.mode===id)));
  scenes.forEach(s=>{{const on=s.dataset.mode===id;s.toggleAttribute("hidden",!on);if(on){{try{{s.setCurrentTime(0);}}catch(e){{}}}}}});
  const m=MODES[id];document.getElementById("mName").textContent=m.name;
  document.getElementById("mText").textContent=m.text;document.getElementById("mPoint").textContent=m.point;}}
document.querySelectorAll("#modes [data-mode]").forEach(b=>b.onclick=()=>setMode(b.dataset.mode));
setMode(scenes[0].dataset.mode);applyPlay();

// 05 NG/OK
document.querySelectorAll("[data-cmp]").forEach(card=>{{
  const [ng,ok]=card.querySelectorAll(".tog button");
  const set=isOk=>{{card.classList.toggle("is-ok",isOk);ng.setAttribute("aria-pressed",String(!isOk));ok.setAttribute("aria-pressed",String(isOk));}};
  ng.onclick=()=>set(false);ok.onclick=()=>set(true);}});

// 07 ￥表示（黒＝基準、赤＝指示で増える分、薄い＝5段階の残り）
document.querySelectorAll(".yen").forEach(y=>{{const v=+y.dataset.v,a=+(y.dataset.plus||0);
  for(let i=0;i<5;i++){{const e=document.createElement("i");e.textContent="￥";if(i<v)e.className="on";else if(i<v+a)e.className="add";y.appendChild(e);}}
  y.setAttribute("aria-label",`5段階中${{v+a}}`);}});
</script>
</body>
</html>
"""
