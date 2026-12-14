from gen import *
from pages_a import plen

PAGES = []
COAT = "#ca8a04"
HARD = "#64748b"

# ============================================================ 3Dプリント
fdm_scene = f"""{T(20,28,"横から見た図（熱溶解積層）",SUB)}
<defs><clipPath id="fclip"><rect x="200" width="400">{an("y","270;110;110","8s","0;.9;1")}{an("height","0;160;160","8s","0;.9;1")}</rect></clipPath></defs>
<rect x="160" y="270" width="480" height="14" fill="{DARK}"/>
<g clip-path="url(#fclip)"><polygon points="280,270 520,270 470,110 330,110" fill="{WORK}"/>
  <g stroke="{WORKS}" stroke-width="1">{''.join(f'<line x1="200" x2="600" y1="{y}" y2="{y}"/>' for y in range(116,270,8))}</g></g>
<g>{mv("0 0;0 -160;0 -160","8s","0;.9;1")}<g>{mv("300 268;500 268;300 268","1s")}
  <rect x="-16" y="-62" width="32" height="30" fill="{TOOLD}"/><polygon points="-10,-32 10,-32 0,-4" fill="{TOOL}"/>
  <circle cx="0" cy="-2" r="3" fill="{HOT}"/></g></g>
{T(650,276,"造形台",INK)}{T(400,326,"溶かした樹脂の細い線をノズルから出し、1層ずつ積み重ねる",SUB,12,"middle")}"""
pb_scene = f"""{T(20,28,"断面図（粉末床溶融結合）",SUB)}
<rect x="190" y="140" width="420" height="150" fill="url(#powder)" stroke="{DARK}" stroke-width="6"/>
<polygon points="300,290 500,290 480,170 320,170" fill="{WORK}"/>
<g stroke="{WORKS}" stroke-width="1">{''.join(f'<line x1="{320-(290-y)*20/120:.0f}" x2="{480+(290-y)*20/120:.0f}" y1="{y}" y2="{y}" />' for y in range(178,290,8))}</g>
<rect x="320" y="166" height="5" fill="{HOT}">{an("width","0;160;160;0","3s","0;.7;.9;1")}</rect>
<line x1="400" y1="40" y2="168" stroke="{HOT}" stroke-width="2.5">{an("x2","320;480;480;320","3s","0;.7;.9;1")}</line>
<rect x="380" y="20" width="40" height="22" fill="{TOOLD}"/>
<g>{mv("0 0;0 0;440 0;440 0","3s","0;.9;.99;1")}<rect x="150" y="146" width="14" height="22" fill="{TOOL}"/></g>
{T(430,34,"レーザー",INK)}{T(620,200,"金属粉末",INK)}{T(140,140,"リコーター",TOOL,12,"end")}
{T(400,326,"粉末を薄く敷き、レーザーで必要な部分だけ溶かして固める。台を下げて次の層を敷く",SUB,12,"middle")}"""

PAGES.append(dict(
    slug="additive", title="3Dプリント", sub="付加製造", en="ADDITIVE MANUFACTURING", cat="付加加工・接合",
    desc="3Dプリント（付加製造）を動きで理解する。造形方式の違い、オーバーハングとサポート、精度とコストの目安。",
    lead="材料を1層ずつ積み重ねて形を作る加工です。型や刃物がいらないので、<strong>削れない内部流路や、複数部品を一体にした形も作れます</strong>。試作や少量生産に向き、量産では成形や切削のほうが安くなります。",
    facts=[("方式","METHOD","熱溶解積層・光造形・粉末焼結"),("得意な形","GOOD AT","試作・内部流路・一体化"),("寸法精度","ACCURACY","±0.1〜0.3mm 程度（方式次第）"),("表面","SURFACE","積層の段差が残る")],
    modes=[
        dict(id="fdm",name="熱溶解積層（FDM）",svg=fdm_scene,
             text="糸状の樹脂をノズルで溶かし、細い線として描きながら1層ずつ積み重ねます。もっとも手軽で安い方式です。",
             point="積層方向（高さ方向）は層と層の間ではがれやすく、強度が弱くなります。力がかかる向きを考えて造形方向を決めます。"),
        dict(id="powder",name="粉末床（金属・樹脂）",svg=pb_scene,
             text="粉末を薄く敷き詰め、レーザーで必要な部分だけを溶かして固めます。これを1層ずつ繰り返します。金属部品も作れます。",
             point="金属の造形品は、表面が粗く、精度も切削に及びません。はめあい面やねじは、造形後に機械加工で仕上げます。"),
    ],
    shapes=[
        ("good","内部流路","削れない曲がった穴も作れます。",f'<rect x="10" y="10" width="100" height="40" fill="{WORK}" stroke="{SUB}"/><path d="M10,22 Q50,22 60,34 T110,40" fill="none" stroke="{FIG}" stroke-width="6"/>'),
        ("good","複数部品の一体化","組立部品を1つにまとめられます。",f'<path d="M15,50 V30 H45 V12 H75 V30 H105 V50 Z" fill="{WORK}" stroke="{SUB}"/>'),
        ("good","ラティス（格子）","軽くて強い内部構造を作れます。",f'<rect x="20" y="10" width="80" height="40" fill="{WORK}" stroke="{SUB}"/>' + "".join(f'<path d="M{x},10 L{x+10},50 M{x+10},10 L{x},50" stroke="{FIG}" stroke-width="2"/>' for x in range(24,96,10))),
        ("so","オーバーハング","大きく張り出す形は、サポート（支え）が必要です。",f'<path d="M30,50 V10 H100 V22 H44 V50 Z" fill="{WORK}" stroke="{SUB}"/><path d="M50,24 V48 M62,24 V48 M74,24 V48 M86,24 V48" stroke="{NG}" stroke-dasharray="2 2"/>'),
        ("so","精度が必要な穴・面","造形のままでは精度が足りません。→ 機械加工",f'<rect x="10" y="10" width="100" height="40" fill="{WORK}" stroke="{SUB}"/><circle cx="60" cy="30" r="11" fill="{FIG}" stroke="{NG}"/>'),
        ("bad","大量生産","1個あたりの時間が減らないので割高です。→ 射出成形",f'<g fill="{WORK}" stroke="{SUB}">' + "".join(f'<rect x="{x}" y="{y}" width="14" height="12"/>' for x in range(14,106,18) for y in (12,34)) + '</g>'),
    ],
    acc=dict(title="精度と表面の目安",head=["方式","寸法精度の目安","表面"],num=False,
             rows=[["熱溶解積層（FDM）","±0.2〜0.5mm","積層の段差が目立つ"],["光造形（SLA）","±0.05〜0.2mm","なめらか"],["粉末焼結（樹脂）","±0.1〜0.3mm","ざらざら"],["金属粉末（L-PBF）","±0.1〜0.2mm","粗い（Ra 6.3〜12.5程度）"]],
             note="一般的な目安です。装置・材料・造形方向・大きさで変わります。"),
    gdt=[("位置関係（一体で造形した形状）","good","一度に造形した形状どうしの位置はそろいます。"),
         ("平面度・反り","so","冷えるときの縮みで反ることがあります。大きく平らな面は特に注意します。"),
         ("造形方向による違い","so","高さ方向と水平方向で、精度も強度も変わります。")],
    ngok=[
        dict(title="張り出しは45°以上の傾斜に",
             ng=f'<path d="M60,135 V30 H240 V60 H100 V135 Z" fill="{WORK}" stroke="{SUB}"/>' + "".join(f'<line x1="{x}" y1="62" x2="{x}" y2="133" stroke="{NG}" stroke-dasharray="3 3"/>' for x in range(115,240,15)) + T(170,100,"サポートが必要",NG,12,"middle"),
             ok=f'<path d="M60,135 V30 H240 V60 H160 L100,120 V135 Z" fill="{WORK}" stroke="{OK}" stroke-width="2"/>' + T(190,110,"45°の傾斜で",OK,12) + T(190,126,"サポート不要",OK,12),
             ngc="水平に大きく張り出す形は、下に支え（サポート）を一緒に造形する必要があります。除去の手間がかかり、跡も残ります。",
             okc="張り出しの下側を45°程度の傾斜にすると、サポートなしで造形できます。"),
        dict(title="精度が必要な穴は後加工",
             ng=f'<rect x="40" y="25" width="220" height="100" fill="{WORK}" stroke="{SUB}"/><circle cx="150" cy="75" r="26" fill="{FIG}" stroke="{NG}" stroke-width="2" stroke-dasharray="3 2"/>' + T(150,145,"造形のままで φ20H7",NG,12,"middle"),
             ok=f'<rect x="40" y="25" width="220" height="100" fill="{WORK}" stroke="{SUB}"/><circle cx="150" cy="75" r="26" fill="{FIG}" stroke="{OK}" stroke-width="2"/><circle cx="150" cy="75" r="22" fill="none" stroke="{SUB}" stroke-dasharray="3 2"/>' + T(150,145,"小さめに造形し、リーマ・中ぐりで仕上げ",OK,12,"middle"),
             ngc="造形のままの穴は、寸法・真円度・粗さがはめあいに必要な精度に届きません。",
             okc="精度が必要な穴は小さめに造形し、造形後にリーマや中ぐりで仕上げます。図面で後加工する面を示します。"),
    ],
    checks=[("方式と材料","FDM・光造形・粉末焼結・金属などと材料を指定します。"),("造形方向","強度と精度が変わるので、必要なら指示します。"),("サポートの可否","サポート跡が困る面を示します。"),("後加工する面","はめあい・ねじ・シール面を示します。"),("強度の向き","力がかかる方向を伝えます。")],
    notes=[("造形方向は図示による。","強度・精度の向きを決める"),("◎部の穴は造形後、リーマ仕上げとする。","精度が必要な面は後加工"),("サポート跡は除去し、なめらかにすること。","外観・組立のため")],
    cost=dict(example="手のひら大の樹脂部品",
              lot=[("1個（試作）",2,"型がいらないので、1個でもすぐ作れる"),("10個",2,"1個あたりの値段はほとんど下がらない"),("100個",2,"台にまとめて造形しても大きくは下がらない"),("1,000個以上",3,"射出成形などのほうがずっと安い")],
              lot_title="個数で値段が下がりにくい",
              factors=[("基準：FDM（樹脂）",1,0,"もっとも手軽な方式"),("光造形・高精細",1,1,"装置と材料が高価"),("金属の造形",1,3,"装置・材料・後処理が高価"),("サポート除去・後加工",1,1,"手作業と機械加工が増える")],
              note="値段は造形する体積・高さ・方式でほぼ決まります。試作は3Dプリント、量産は成形や切削、と使い分けます。"),
))

# ============================================================ 溶接・接合
arc_scene = f"""{T(20,28,"上から見た図",SUB)}
<rect x="120" y="120" width="275" height="120" fill="{WORK}"/><rect x="405" y="120" width="275" height="120" fill="{WORK}"/>
<rect x="120" y="168" height="24" rx="10">{an("width","0;560;560","6s","0;.85;1")}{an("fill",f"{HOT};#c2410c;{WORKS}","6s","0;.5;1")}</rect>
<g stroke="{WORKS}" stroke-width="1.2">{''.join(f'<path d="M{x},170 q6,10 0,20" fill="none" opacity="0">{an("opacity",f"0;0;1;1",f"6s",f"0;{(x-120)/560*.85+.02:.3f};{(x-120)/560*.85+.03:.3f};1")}</path>' for x in range(130,680,10))}</g>
<g>{mv("120 180;680 180;680 180","6s","0;.85;1")}
  <circle r="20" fill="#fde68a" opacity=".6">{an("r","14;24;14",".2s")}</circle><circle r="7" fill="#fff"/>
  <rect x="-8" y="-110" width="16" height="70" rx="3" fill="{TOOLD}" transform="rotate(25)"/><polygon points="-6,-44 6,-44 2,-10 -2,-10" fill="{TOOL}" transform="rotate(25)"/>
  {''.join(f'<line x1="0" y1="0" x2="{dx}" y2="{dy}" stroke="{CHIP}" stroke-width="2" stroke-linecap="round">{an("opacity","1;0;1",".25s",begin=f"-{i*.06}s")}</line>' for i,(dx,dy) in enumerate([(-30,-26),(-20,30),(-38,6),(-14,-36)]))}
</g>
{T(130,110,"母材",INK)}{T(560,270,"溶接ビード",INK)}{T(400,326,"アークの熱で母材と溶接棒（ワイヤ）を溶かし、つなぎ目を一体にする",SUB,12,"middle")}"""
spot_scene = f"""{T(20,28,"断面図（スポット溶接）",SUB)}
<rect x="160" y="160" width="340" height="14" fill="{WORK}" stroke="{WORKS}"/><rect x="300" y="174" width="340" height="14" fill="{WORK}" stroke="{WORKS}"/>
<g>{mv("0 -40;0 0;0 0;0 -40","3s","0;.25;.75;1")}<rect x="385" y="50" width="30" height="80" fill="{TOOLD}"/><polygon points="385,130 415,130 408,160 392,160" fill="{TOOL}"/></g>
<g>{mv("0 40;0 0;0 0;0 40","3s","0;.25;.75;1")}<rect x="385" y="218" width="30" height="80" fill="{TOOLD}"/><polygon points="392,188 408,188 415,218 385,218" fill="{TOOL}"/></g>
<ellipse cx="400" cy="174" rx="0" ry="0">{an("rx","0;0;16;16;16","3s","0;.3;.55;.9;1")}{an("ry","0;0;9;9;9","3s","0;.3;.55;.9;1")}{an("fill",f"{HOT};{HOT};{HOT};#7c2d12;#7c2d12","3s","0;.3;.55;.75;1")}</ellipse>
{T(440,110,"電極（はさんで電流を流す）",TOOLD)}{T(440,214,"ナゲット（溶けて固まった部分）",INK)}
{T(400,326,"2枚の板を電極ではさみ、大きな電流を流して接触部を溶かしてつなぐ。板金の箱や車体に使う",SUB,12,"middle")}"""

PAGES.append(dict(
    slug="welding", title="溶接・接合", sub="ようせつ・せつごう", en="WELDING / JOINING", cat="付加加工・接合",
    desc="溶接・接合（アーク溶接・スポット溶接など）を動きで理解する。溶接ひずみ、溶接後の加工、溶接線の配置、コストの目安。",
    lead="部品どうしを熱で溶かして一体にしたり、ろう材や接着剤でつないだりする加工です。<strong>大きな構造物を、板や形鋼を組み合わせて作れます</strong>。一方で熱によるひずみが必ず出るので、精度が必要な面は溶接後に加工するのが基本です。",
    facts=[("方法","METHOD","アーク（TIG・MIG）・スポット・ろう付け"),("得意な形","GOOD AT","架台・フレーム・箱物"),("寸法精度","ACCURACY","溶接のまま ±1mm 程度〜"),("表面","SURFACE","溶接ビードが残る")],
    modes=[
        dict(id="arc",name="アーク溶接",svg=arc_scene,
             text="電極と母材の間にアーク（放電の熱）を出し、母材と溶接ワイヤを溶かしながらつなぎ目に沿って進みます。溶けて固まった部分が溶接ビードです。",
             point="溶接の熱で部品は必ずひずみます。精度が必要な面は、溶接したあとに機械加工で仕上げるように削り代を残します。"),
        dict(id="spot",name="スポット溶接",svg=spot_scene,
             text="重ねた2枚の板を電極ではさんで圧力をかけ、大きな電流を一瞬流して、接触部を点状に溶かしてつなぎます。",
             point="溶接材料がいらず速いので、板金の量産に向きます。電極が両側から入れる位置にしか打てません。"),
    ],
    shapes=[
        ("good","架台・フレーム","形鋼や角パイプを組み合わせて大きな構造を作れます。",f'<path d="M20,50 V12 H100 V50" fill="none" stroke="{WORKS}" stroke-width="6"/><path d="M20,30 H100" stroke="{WORKS}" stroke-width="4"/><circle cx="20" cy="12" r="4" fill="{HOT}"/><circle cx="100" cy="12" r="4" fill="{HOT}"/>'),
        ("good","板金の箱の角","曲げた板の角を溶接して閉じます。",f'<path d="M20,50 V12 H100 V50" fill="none" stroke="{WORKS}" stroke-width="5"/><circle cx="20" cy="12" r="5" fill="{HOT}"/><circle cx="100" cy="12" r="5" fill="{HOT}"/>'),
        ("good","部品の一体化","ボルト締結を減らし、軽く丈夫にできます。",f'<rect x="20" y="30" width="80" height="16" fill="{WORK}" stroke="{SUB}"/><rect x="52" y="10" width="16" height="20" fill="{WORK}" stroke="{SUB}"/><path d="M46,30 L52,24 M74,30 L68,24" stroke="{HOT}" stroke-width="4"/>'),
        ("so","薄板","ひずみや穴あきが起きやすくなります。",f'<path d="M10,32 Q60,20 110,32" fill="none" stroke="{WORKS}" stroke-width="3"/><circle cx="60" cy="26" r="4" fill="none" stroke="{NG}"/>'),
        ("so","精度が必要な面","溶接のままでは精度が出ません。→ 溶接後に加工",f'<path d="M10,40 Q60,30 110,40 V50 H10 Z" fill="{WORK}" stroke="{NG}"/>'),
        ("bad","異なる金属どうし","鋼とアルミなどは一般的な溶接ではつなげません。→ 締結・ろう付け",f'<rect x="14" y="20" width="46" height="20" fill="{WORK}" stroke="{SUB}"/><rect x="60" y="20" width="46" height="20" fill="#e5e7eb" stroke="{SUB}"/><line x1="60" y1="16" x2="60" y2="44" stroke="{NG}" stroke-width="2"/>'),
    ],
    acc=dict(title="精度の目安",head=["状態","寸法精度の目安","備考"],num=False,
             rows=[["アーク溶接のまま","±1mm 程度〜","大きさ・溶接量でひずみが変わる"],["溶接後に機械加工","±0.05mm 程度〜","加工面は機械加工の精度になる"],["スポット溶接の位置","±1mm 程度","治具の精度で決まる"]],
             note="一般的な目安です。溶接構造物は、ひずみ取りや応力除去焼なましで寸法を安定させることがあります。"),
    gdt=[("平面度・直角度","so","溶接の熱でゆがみます。厳しい値は溶接後の機械加工で出します。"),
         ("溶接後に加工した面どうし","good","溶接後に同じ段取りで加工すれば、面や穴の関係は精度よく出せます。"),
         ("長期の寸法安定性","so","溶接の残留応力で、加工後に少しずつ変形することがあります。応力除去を検討します。")],
    ngok=[
        dict(title="精度が必要な面は溶接後に加工",
             ng=f'<path d="M30,110 Q150,90 270,110 V126 Q150,106 30,126 Z" fill="{WORK}" stroke="{NG}" stroke-width="2"/><rect x="60" y="40" width="16" height="66" fill="{WORK}" stroke="{SUB}"/><rect x="224" y="40" width="16" height="66" fill="{WORK}" stroke="{SUB}"/>' + T(150,30,"先に仕上げた面が溶接で反る",NG,12,"middle"),
             ok=f'<rect x="30" y="100" width="240" height="22" fill="{WORK}" stroke="{SUB}"/><line x1="30" y1="122" x2="270" y2="122" stroke="{OK}" stroke-width="4"/><rect x="60" y="34" width="16" height="66" fill="{WORK}" stroke="{SUB}"/><rect x="224" y="34" width="16" height="66" fill="{WORK}" stroke="{SUB}"/>' + T(150,145,"溶接 → 応力除去 → 機械加工",OK,12,"middle"),
             ngc="溶接の前に精度の必要な面を仕上げても、溶接の熱でゆがんで寸法が狂ってしまいます。",
             okc="精度が必要な面は削り代を残して溶接し、ひずみ取りや応力除去のあとに機械加工で仕上げます。"),
        dict(title="溶接線を1か所に集中させない",
             ng=f'<rect x="40" y="110" width="220" height="16" fill="{WORK}" stroke="{SUB}"/><rect x="40" y="20" width="16" height="90" fill="{WORK}" stroke="{SUB}"/><polygon points="56,110 56,40 126,110" fill="{WORK}" stroke="{SUB}"/><circle cx="58" cy="108" r="12" fill="none" stroke="{NG}" stroke-width="2"/>' + T(150,145,"3方向の溶接が隅で交わる",NG,12,"middle"),
             ok=f'<rect x="40" y="110" width="220" height="16" fill="{WORK}" stroke="{SUB}"/><rect x="40" y="20" width="16" height="90" fill="{WORK}" stroke="{SUB}"/><path d="M56,96 A14,14 0 0 0 70,110 L126,110 L56,40 Z" fill="{WORK}" stroke="{SUB}"/><path d="M56,96 A14,14 0 0 0 70,110" fill="none" stroke="{OK}" stroke-width="2.5"/>' + T(150,145,"隅を切り欠いて（スカラップ）交差を避ける",OK,12,"middle"),
             ngc="溶接線が1か所で交わると、熱と応力が集中して割れやゆがみの原因になります。",
             okc="補強板の隅を円弧状に切り欠いて（スカラップ）、溶接線が交わらないようにします。"),
    ],
    checks=[("溶接記号","継手の形・脚長・溶接長さを記号で指示します。"),("溶接の範囲と長さ","全周か断続か、長さとピッチを示します。"),("ひずみ取り・応力除去","寸法安定性が必要なら指示します。"),("溶接後の加工面","削り代と加工面を示します。"),("ビードの仕上げ","外観面はグラインダー仕上げなどを指示します。")],
    notes=[("溶接記号はJIS Z 3021による。","溶接の指示方法"),("溶接後、応力除去焼なましを行うこと。","加工後の変形を防ぐ"),("▽印の面は溶接後に機械加工とする。","精度が必要な面")],
    cost=dict(example="鋼の架台（1m角程度）",
              lot=[("1個（試作）",3,"治具なしで手作業で組む"),("10個",2,"簡単な治具を作って位置決めを早くできる"),("100個",2,"治具で品質がそろう"),("1,000個以上",1,"ロボット溶接で自動化できる")],
              factors=[("基準：溶接箇所が少ない",1,0,"組立と溶接が短い"),("溶接長さが長い",1,1,"溶接時間とひずみが増える"),("溶接後の機械加工",1,1,"大きな部品の加工は段取りが大変"),("ひずみ取り・応力除去",1,1,"熱処理や矯正の工程が増える"),("ビードの外観仕上げ",1,1,"グラインダーでの手作業が増える")],
              note="溶接量（長さ・脚長）を必要最小限にすると、時間とひずみの両方が減ります。"),
))

# ============================================================ 熱処理
gpts = [(160,262),(270,100),(400,100),(420,250),(470,250),(500,190),(600,190),(650,258),(700,258)]
gd = "M" + " L".join(f"{x},{y}" for x, y in gpts); GL = plen(gpts)
cum = [0]
for i in range(len(gpts)-1): cum.append(cum[-1] + math.dist(gpts[i], gpts[i+1]))
kp = [c / GL * .9 for c in cum]
colors = ["#b8c0ca", "#ef4444", "#ef4444", "#94a3b8", "#94a3b8", "#fb923c", "#fb923c", "#b8c0ca", "#b8c0ca"]
ckt = ";".join(f"{k:.3f}" for k in kp) + ";1"
cval = ";".join(colors) + f";{colors[-1]}"
quench_scene = f"""{T(20,28,"焼入れ・焼戻しの温度変化",SUB)}
<line x1="150" y1="270" x2="720" y2="270" stroke="{INK}" stroke-width="1.5" marker-end="url(#ah-ink)"/><line x1="150" y1="270" x2="150" y2="60" stroke="{INK}" stroke-width="1.5" marker-end="url(#ah-ink)"/>
{T(140,64,"温度",INK,12,"end")}{T(720,290,"時間",INK,12,"end")}
<path d="{gd}" fill="none" stroke="#e5e7eb" stroke-width="4"/>
<path d="{gd}" fill="none" stroke="{NG}" stroke-width="4" stroke-dasharray="{GL:.0f}" stroke-dashoffset="{GL:.0f}">{an("stroke-dashoffset",f"{GL:.0f};0;0","7s","0;.9;1")}</path>
<circle r="7" fill="{NG}"><animateMotion dur="7s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;.9;1" calcMode="linear" path="{gd}"/></circle>
{T(205,200,"加熱",INK,13)}{T(335,92,"保持",INK,13,"middle")}{T(430,170,"急冷（焼入れ）",TOOLD,13)}{T(550,182,"焼戻し",INK,13,"middle")}
<rect x="600" y="60" width="120" height="70" rx="8" fill="#fff" stroke="#dcd6ca"/>
<rect x="620" y="80" width="80" height="30" rx="3">{an("fill",cval,"7s",ckt)}</rect>{T(660,148,"部品の色",SUB,12,"middle")}
{T(400,326,"硬くする「焼入れ」と、粘り強さを戻す「焼戻し」は、ふつうセットで行う",SUB,12,"middle")}"""
ind_scene = f"""{T(20,28,"断面図（高周波焼入れ）",SUB)}
<line x1="80" y1="175" x2="720" y2="175" stroke="{WORKS}" stroke-dasharray="14 4 2 4"/>
<rect x="120" y="130" width="560" height="90" fill="{WORK}"/>
<rect x="160" y="130" height="10" fill="{HARD}">{an("width","0;420;420;0","6s","0;.85;.95;1")}</rect>
<rect x="160" y="210" height="10" fill="{HARD}">{an("width","0;420;420;0","6s","0;.85;.95;1")}</rect>
<g>{mv("160 0;580 0;580 0;160 0","6s","0;.85;.95;1")}
  <rect x="0" y="130" width="34" height="12" fill="{HOT}"/><rect x="0" y="208" width="34" height="12" fill="{HOT}"/>
  {''.join(f'<ellipse cx="{x}" cy="175" rx="7" ry="62" fill="none" stroke="{TOOL}" stroke-width="5"/>' for x in (6,18,30))}
  {''.join(f'<circle cx="-14" r="2.5" fill="#38bdf8"><animate attributeName="cy" values="{a};{b}" dur=".4s" begin="-{d}s" repeatCount="indefinite"/></circle>' for a,b,d in [(100,128,0),(96,128,.2),(250,222,.1),(254,222,.3)])}
</g>
{T(130,110,"コイル（高周波の電流で表面だけを加熱）",TOOLD)}{T(130,250,"冷却水で急冷",'#0284c7')}
{T(400,326,"表面だけが硬くなり（灰色の層）、中心は粘り強いまま残る",SUB,12,"middle")}"""

PAGES.append(dict(
    slug="heat-treatment", title="熱処理", sub="ねつしょり", en="HEAT TREATMENT", cat="熱処理・表面処理",
    desc="熱処理（焼入れ・焼戻し・高周波焼入れなど）を動きで理解する。硬さの指示、焼割れと変形、加工の順番、コストの目安。",
    lead="金属を加熱・冷却して、硬さ・強さ・粘り強さを変える処理です。形は変えませんが、<strong>変形や寸法変化が必ず起きる</strong>ので、加工の順番と削り代を考えて設計します。",
    facts=[("種類","TYPE","焼入れ焼戻し・浸炭・高周波・焼なまし"),("目的","PURPOSE","硬さ・強さ・粘りの調整"),("寸法","DIMENSION","変形・寸法変化あり（後加工で修正）"),("表面","SURFACE","酸化スケールが付くことも")],
    modes=[
        dict(id="quench",name="焼入れ・焼戻し",svg=quench_scene,
             text="鋼を赤くなるまで加熱して保持し、水や油で急に冷やすと硬くなります（焼入れ）。そのままでは硬いがもろいので、もう一度ほどよく加熱して粘り強さを戻します（焼戻し）。",
             point="焼入れで硬くなるのは、炭素を十分に含む鋼（S45C・SCM440・SKD11など）です。低炭素鋼は、表面に炭素をしみ込ませる浸炭焼入れを使います。"),
        dict(id="induction",name="高周波焼入れ",svg=ind_scene,
             text="コイルに高周波の電流を流して部品の表面だけを急速に加熱し、すぐに水で冷やします。表面は硬く、中心は粘り強いままになります。",
             point="軸の摺動部や歯車の歯面など、必要な範囲だけを硬くできます。図面には焼入れ範囲と有効硬化層深さを指示します。"),
    ],
    shapes_title="向いている部品・注意する形",
    shapes=[
        ("good","軸・歯車（表面硬化）","表面は硬く、中心は粘り強くできます。",f'<path d="{gear_path(60,30,18,5,14)}" fill="{WORK}" stroke="{HARD}" stroke-width="2.5"/>'),
        ("good","金型・刃物","硬さと耐摩耗性が必要な部品です。",f'<polygon points="15,40 90,40 105,20 15,20" fill="{WORK}" stroke="{SUB}"/><line x1="90" y1="40" x2="105" y2="20" stroke="{HARD}" stroke-width="3"/>'),
        ("good","均一な肉厚の形","冷え方がそろい、変形や割れが少なくなります。",f'<rect x="15" y="18" width="90" height="24" fill="{WORK}" stroke="{SUB}"/>'),
        ("so","細長い・薄い部品","曲がりや反りが出やすくなります。",f'<path d="M6,30 Q60,22 114,30" fill="none" stroke="{WORKS}" stroke-width="6"/>'),
        ("bad","鋭い隅・急な断面変化","焼割れの原因になります。",f'<path d="M10,50 V14 H55 V34 H110 V50 Z" fill="{WORK}" stroke="{SUB}"/><polyline points="55,34 59,38 56,42 60,46" fill="none" stroke="{NG}" stroke-width="1.5"/>'),
        ("bad","焼きが入らない材料","SS400などの低炭素鋼は、ふつうの焼入れでは硬くなりません。",f'<rect x="20" y="14" width="80" height="32" fill="{WORK}" stroke="{SUB}"/>' + T(60,35,"SS400",INK,12,"middle")),
    ],
    acc_toc="硬さ",
    acc=dict(title="硬さと硬化層の目安",en="HARDNESS",head=["処理","硬さの目安","備考"],num=False,
             rows=[["焼入れ焼戻し（S45C）","HRC 20〜50 程度","焼戻し温度で硬さを調整する"],["浸炭焼入れ","表面 HRC 58〜62 程度","硬化層 0.5〜1.5mm 程度"],["高周波焼入れ","表面 HRC 50〜58 程度","硬化層 1〜3mm 程度"],["焼なまし","柔らかくなる","加工しやすくする・ひずみを取る"]],
             note="一般的な目安です。材料・大きさ・処理条件で変わります。硬さは「HRC40〜45」のように範囲で指示します。"),
    gdt=[("真直度・平面度","so","焼入れで曲がり・反りが出ます。厳しい値は熱処理後の研削で出します。"),
         ("寸法変化","so","組織が変わるため、寸法がわずかに伸び縮みします。はめあい面には研削代を残します。"),
         ("熱処理後の研削","good","焼入れ後に研削すれば、硬さと精度の両方を得られます。")],
    ngok=[
        dict(title="段の隅にはRを付ける",
             ng=f'<path d="M20,132 V40 H150 V80 H280 V132 Z" fill="{WORK}" stroke="{SUB}"/><polyline points="150,80 156,90 151,98 158,108" fill="none" stroke="{NG}" stroke-width="2.5"/>' + T(170,64,"ピン角から焼割れ",NG,12),
             ok=f'<path d="M20,132 V40 H150 V64 A16,16 0 0 0 166,80 H280 V132 Z" fill="{WORK}" stroke="{SUB}"/>' + T(176,64,"隅にRを付ける",OK,12),
             ngc="鋭い隅は、焼入れのときに応力が集中して割れ（焼割れ）が起きやすくなります。",
             okc="段の隅にはできるだけ大きなRを付け、断面の変化をなだらかにします。"),
        dict(title="研削代を残して熱処理",
             ng=''.join([f'<rect x="{x}" y="45" width="78" height="40" rx="6" fill="#fff" stroke="{SUB}"/>' for x in (12,111,210)]) + T(51,70,"仕上げ加工",INK,11,"middle") + T(150,70,"焼入れ",INK,11,"middle") + T(249,64,"曲がり・",NG,11,"middle") + T(249,78,"寸法変化",NG,11,"middle") + A(90,65,109,65,"ink",1.5) + A(189,65,208,65,"ng",1.5) + T(150,120,"仕上げたあとに熱処理すると狂う",NG,12,"middle"),
             ok=''.join([f'<rect x="{x}" y="45" width="78" height="40" rx="6" fill="#fff" stroke="{SUB}"/>' for x in (12,111,210)]) + T(51,64,"荒加工",INK,11,"middle") + T(51,78,"（研削代）",INK,11,"middle") + T(150,70,"焼入れ",INK,11,"middle") + T(249,70,"研削仕上げ",OK,11,"middle") + A(90,65,109,65,"ink",1.5) + A(189,65,208,65,"ok",1.5) + T(150,120,"研削代を残し、熱処理後に研削",OK,12,"middle"),
             ngc="仕上げ寸法まで加工してから焼入れすると、変形や寸法変化で精度が狂い、硬くなった後では直すのも大変です。",
             okc="精度が必要な面は研削代を残して荒加工し、焼入れ後に研削で仕上げます。"),
    ],
    checks=[("材料","焼入れできる材料か確認します。"),("処理の種類","焼入れ焼戻し・浸炭・高周波などを指定します。"),("硬さ","HRC40〜45 のように範囲で指示します。"),("硬化層深さと範囲","部分焼入れは範囲と有効硬化層深さを示します。"),("処理後の工程","研削やひずみ取りを指示します。")],
    notes=[("焼入れ焼戻し HRC 40〜45","硬さは範囲で指示"),("◎部 高周波焼入れ、有効硬化層深さ 1〜2mm","範囲と深さを示す"),("熱処理後、◎部を研削仕上げとする。","変形を研削で取る")],
    cost=dict(example="S45Cの軸（φ30×200mm程度）",
              lot=[("1個（試作）",4,"炉に入れる最低料金がかかる"),("10個",3,"まとめて炉に入れられる"),("100個",2,"1回の処理で多く入れられる"),("1,000個以上",1,"連続炉で効率よく処理できる")],
              factors=[("基準：焼入れ焼戻し",1,0,"一般的な処理"),("浸炭焼入れ",1,1,"処理時間が長い"),("部分焼入れ（高周波）",1,1,"範囲に合わせたコイルと段取り"),("曲がり取り",1,1,"矯正の手作業が増える"),("真空熱処理（スケールなし）",1,1,"設備が高価")],
              note="熱処理は外注することが多く、ロット単位の料金になりがちです。同じ材料・同じ処理の部品をまとめて出すと安くなります。"),
))

# ============================================================ 表面処理
plate_scene = f"""{T(20,28,"めっき（模式図）",SUB)}
<path d="M200,120 V300 H520 V120" fill="none" stroke="{DARK}" stroke-width="6"/>
<rect x="203" y="150" width="314" height="147" fill="#bfdbfe"/>
<g>{mv("0 0;0 130;0 130;0 0;0 0","6s","0;.25;.7;.9;1")}
  <line x1="360" y1="10" x2="360" y2="60" stroke="{DARK}" stroke-width="3"/>
  <rect x="310" y="60" width="100" height="60" rx="3" fill="{WORK}"/>
  <rect x="310" y="60" width="100" height="60" rx="3" fill="none" stroke="{COAT}" stroke-width="5" opacity="0">{an("opacity","0;0;1;1;0","6s","0;.3;.7;.98;1")}</rect>
</g>
{T(530,290,"めっき液",'#0369a1')}
<rect x="570" y="60" width="190" height="150" rx="8" fill="#fff" stroke="#dcd6ca"/>{T(584,84,"表面の拡大（断面）",SUB,12)}
<rect x="590" y="150" width="150" height="40" fill="{WORK}"/>
<rect x="590" width="150" fill="{COAT}">{an("y","150;150;132;132;150","6s","0;.3;.7;.98;1")}{an("height","0;0;18;18;0","6s","0;.3;.7;.98;1")}</rect>
{T(600,124,"膜（数µm〜数十µm）",COAT,12)}
{T(400,326,"液に入れて電気や化学反応で表面に金属の膜を付ける。膜の厚さぶん寸法が大きくなる",SUB,12,"middle")}"""
anod_scene = f"""{T(20,28,"アルマイト（断面の拡大）",SUB)}
<rect x="160" y="150" width="480" height="140" fill="{WORK}"/>
<line x1="140" y1="150" x2="660" y2="150" stroke="{INK}" stroke-dasharray="6 4"/>{T(670,154,"元の表面",INK,12)}
<rect x="160" width="480" fill="#a5b4fc">{an("y","150;150;120;120;150","6s","0;.15;.75;.95;1")}{an("height","0;0;60;60;0","6s","0;.15;.75;.95;1")}</rect>
<g stroke="#818cf8" stroke-width="1.5">{''.join(f'<line x1="{x}" x2="{x}"><animate attributeName="y1" values="150;150;122;122;150" keyTimes="0;.15;.75;.95;1" dur="6s" repeatCount="indefinite"/><animate attributeName="y2" values="150;150;178;178;150" keyTimes="0;.15;.75;.95;1" dur="6s" repeatCount="indefinite"/></line>' for x in range(176,640,16))}</g>
<g opacity="0">{an("opacity","0;0;1;1;0","6s","0;.7;.75;.95;1")}
  <line x1="120" y1="120" x2="120" y2="150" stroke="{TOOLD}" marker-start="url(#ah-tool)" marker-end="url(#ah-tool)"/>{T(112,140,"外側へ約半分",TOOLD,12,"end")}
  <line x1="120" y1="150" x2="120" y2="180" stroke="{NG}" marker-start="url(#ah-ng)" marker-end="url(#ah-ng)"/>{T(112,172,"内側へ約半分",NG,12,"end")}
</g>
{T(380,240,"アルミの素材",INK,13)}{T(400,326,"アルミの表面を電気分解で酸化させて膜を作る。膜は外側と内側の両方へ成長する",SUB,12,"middle")}"""

PAGES.append(dict(
    slug="surface-treatment", title="表面処理", sub="めっき・アルマイト・塗装", en="SURFACE TREATMENT", cat="熱処理・表面処理",
    desc="表面処理（めっき・アルマイト・塗装など）を動きで理解する。膜厚と寸法、マスキング、角の形、コストの目安。",
    lead="部品の表面に膜を作って、錆び・摩耗を防いだり、見た目や電気的な性質を変えたりする処理です。<strong>膜の厚さぶん寸法が変わる</strong>ので、はめあい部やねじは処理後の寸法を考えて設計します。",
    facts=[("種類","TYPE","めっき・アルマイト・塗装・黒染め"),("目的","PURPOSE","防錆・耐摩耗・外観・絶縁"),("寸法","DIMENSION","膜厚ぶん変わる（数µm〜）"),("外観","APPEARANCE","色・光沢を選べる")],
    modes=[
        dict(id="plating",name="めっき",svg=plate_scene,
             text="部品をめっき液に入れ、電気（電気めっき）や化学反応（無電解めっき）で表面に金属の膜を付けます。亜鉛・ニッケル・クロムなどがあります。",
             point="電気めっきは角や縁に厚く、穴の奥には薄く付きます。均一な膜が必要なら、無電解ニッケルめっきを選びます。"),
        dict(id="anodize",name="アルマイト",svg=anod_scene,
             text="アルミを電解液の中で電気分解し、表面に硬い酸化膜を作ります。染料で色も付けられます。",
             point="膜は外側と内側におよそ半分ずつ成長するので、寸法は膜厚の約半分だけ大きくなります。硬質アルマイトは膜が厚く、寸法変化も大きくなります。"),
    ],
    shapes_title="向いている部品・注意する形",
    shapes=[
        ("good","外装・カバー","色と光沢で見た目を整えます。",f'<rect x="15" y="15" width="90" height="30" rx="4" fill="#475569" stroke="{SUB}"/>'),
        ("good","摺動面","硬質クロム・硬質アルマイトで耐摩耗性を上げます。",f'<rect x="10" y="20" width="100" height="20" fill="{WORK}" stroke="{SUB}"/><line x1="10" y1="20" x2="110" y2="20" stroke="{COAT}" stroke-width="3"/>'),
        ("good","ねじ・小物","亜鉛めっきで錆びを防ぎます。",f'<rect x="10" y="16" width="20" height="28" fill="{COAT}" opacity=".6" stroke="{SUB}"/><polygon points="30,24 {zig(30,110,20,24,6)} 110,24 110,36 {zig(110,30,40,36,6)} 30,36" fill="{COAT}" opacity=".6" stroke="{SUB}"/>'),
        ("so","袋穴・深い穴の内側","液が回りにくく、膜が薄くなります。",f'<rect x="10" y="10" width="100" height="40" fill="{WORK}" stroke="{COAT}" stroke-width="2"/><rect x="50" y="10" width="20" height="32" fill="{FIG}" stroke="{NG}" stroke-dasharray="2 2"/>'),
        ("so","はめあい部・ねじ","膜厚で寸法が変わります。マスキングや寸法の調整が必要です。",f'<rect x="10" y="10" width="100" height="40" fill="{WORK}" stroke="{COAT}" stroke-width="2"/><circle cx="60" cy="30" r="11" fill="{FIG}" stroke="{NG}"/>' + T(60,34,"H7",NG,10,"middle")),
        ("bad","鋭いエッジ","膜が薄くなったり、はがれたりします。",f'<polygon points="15,48 105,48 105,12" fill="{WORK}" stroke="{COAT}" stroke-width="2"/><circle cx="105" cy="13" r="6" fill="none" stroke="{NG}"/>'),
    ],
    acc_toc="膜厚",
    acc=dict(title="膜厚の目安",en="THICKNESS",head=["処理","膜厚の目安","主な目的"],num=False,
             rows=[["電気亜鉛めっき","5〜15µm","鋼の防錆（ねじ・小物）"],["無電解ニッケルめっき","5〜20µm","均一な膜・防錆・耐摩耗"],["硬質クロムめっき","10〜50µm","耐摩耗（シャフト・ロッド）"],["アルマイト","5〜25µm（硬質は20〜50µm）","アルミの防錆・着色・絶縁"],["黒染め","1µm程度","寸法をほぼ変えない軽い防錆"],["塗装","20〜100µm","外観・防錆"]],
             note="一般的な目安です。処理の種類・条件・部品の形で変わります。膜厚は「10µm以上」のように指示します。"),
    gdt=[("処理後の寸法","so","膜厚ぶん寸法が変わります。図面の寸法が処理前か処理後かを明記します。"),
         ("均一な膜（無電解ニッケル）","good","形に関係なくほぼ均一に付くので、寸法を管理しやすい処理です。"),
         ("マスキング部の境目","so","マスキングした部分との境目に段差ができます。範囲をはっきり指示します。")],
    ngok=[
        dict(title="はめあい部は膜厚を考える",
             ng=f'<rect x="40" y="30" width="220" height="90" fill="{WORK}" stroke="{COAT}" stroke-width="5"/><rect x="132" y="30" width="36" height="90" fill="{FIG}" stroke="{COAT}" stroke-width="5"/><rect x="134" y="10" width="32" height="120" fill="{TOOL}" opacity=".6"/>' + T(150,145,"膜で穴が小さくなりピンが入らない",NG,12,"middle"),
             ok=f'<rect x="40" y="30" width="220" height="90" fill="{WORK}" stroke="{COAT}" stroke-width="5"/><rect x="132" y="30" width="36" height="90" fill="{FIG}" stroke="{OK}" stroke-width="2" stroke-dasharray="4 2"/><rect x="134" y="10" width="32" height="120" fill="{TOOL}" opacity=".6"/>' + T(150,145,"穴の内側はマスキング（処理しない）",OK,12,"middle"),
             ngc="めっき前の寸法でH7の穴を作っても、膜が付くと穴が小さくなり、ピンや軸受が入らなくなります。",
             okc="はめあい部はマスキングして処理しないか、処理後の寸法で公差を指示し、加工側で膜厚ぶんを見込んでもらいます。"),
        dict(title="角には小さな面取り・R",
             ng=f'<path d="M40,130 V40 H260 V130" fill="{WORK}" stroke="none"/><path d="M40,130 V40 H260 V130" fill="none" stroke="{COAT}" stroke-width="6"/><circle cx="40" cy="40" r="10" fill="none" stroke="{NG}" stroke-width="2"/><circle cx="260" cy="40" r="10" fill="none" stroke="{NG}" stroke-width="2"/>' + T(150,90,"角の膜が薄い・はがれる",NG,12,"middle"),
             ok=f'<path d="M40,130 V54 Q40,40 54,40 H246 Q260,40 260,54 V130" fill="{WORK}" stroke="{COAT}" stroke-width="6"/>' + T(150,90,"小さなRで膜を均一に",OK,12,"middle"),
             ngc="鋭い角は、塗装やアルマイトの膜が薄くなったり欠けたりして、そこから錆びやはがれが始まります。",
             okc="外側の角には小さな面取りやR（C0.3〜0.5程度）を付けると、膜が均一に付きます。"),
    ],
    checks=[("処理の種類と色","白アルマイト・黒アルマイト・三価クロメートなど。"),("膜厚","「10µm以上」のように指示します。"),("寸法は処理前か処理後か","はめあい部では特に重要です。"),("マスキング範囲","処理しない面・穴を図示します。"),("環境規制","六価クロムを使わない処理などを指定します。")],
    notes=[("白アルマイト処理、膜厚10µm以上","種類と膜厚"),("寸法は処理後の値を示す。","膜厚の扱いをはっきりさせる"),("φ10H7の穴はマスキングのこと。","はめあい部を守る"),("電気亜鉛めっき、三価クロメート処理とする。","環境規制に対応")],
    cost=dict(example="手のひら大のアルミ部品",
              lot=[("1個（試作）",4,"ロット単位の最低料金がかかる"),("10個",3,"まとめて処理できる"),("100個",2,"治具にまとめて掛けて処理できる"),("1,000個以上",1,"自動ラインで処理できる")],
              factors=[("基準：黒染め・亜鉛めっき",1,0,"一般的で安い処理"),("アルマイト・無電解ニッケル",1,1,"処理時間と管理が増える"),("硬質クロム・硬質アルマイト",1,2,"厚い膜と後研削が必要なことも"),("マスキング",1,1,"手作業で範囲を覆う"),("色指定・外観検査",1,1,"色合わせと検査が増える")],
              note="表面処理は外注することが多く、ロット料金がかかります。同じ処理の部品をまとめて出すと安くなります。"),
))
