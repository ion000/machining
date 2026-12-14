from gen import *

def vzig(xe, inward, y0, y1, p):
    """縦方向のねじ山（xe=壁の位置、inward=材料側へのへこみ量・符号付き）"""
    pts, y, i = [], y0, 0
    while y <= y1:
        pts.append(f"{xe + (inward if i % 2 else 0):.1f},{y:.1f}")
        y += p / 2; i += 1
    return " ".join(pts)

def plen(pts):
    return sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))

PAGES = []

# ============================================================ フライス
mill_face = f"""
<rect x="80" y="280" width="640" height="16" fill="{DARK}"/>
<rect x="150" y="170" width="500" height="110" fill="{WORK}"/>
<rect x="150" y="166" height="19" fill="{BG}">{an("width","0;0;500;500;0","5s","0;.082;.768;.95;1")}</rect>
<rect x="150" y="170" width="500" height="110" fill="none" stroke="{WORKS}" stroke-dasharray="5 4"/>
{T(170,240,"工作物")}{T(640,320,"点線＝削る前の素材",SUB,12,"end")}
<g>{mv("90 0;710 0;710 0;90 0","5s","0;.85;.95;1")}
  <rect x="-14" y="30" width="28" height="65" fill="{TOOLD}"/>
  <rect x="-60" y="95" width="120" height="80" rx="4" fill="{TOOL}"/>
  <path d="M-46,86 A46,8 0 1 0 46,86" fill="none" stroke="{INK}" stroke-width="2" marker-end="url(#ah-ink)"/>
  {''.join(f'<rect y="175" width="12" height="10" fill="{TOOLD}">{an("x","-58;46",".5s",begin=f"-{k*0.125}s")}</rect>' for k in range(4))}
  {sparks(62,180,3)}
  {A(-40,18,40,18)}{T(-40,10,"送り",TOOL,13,fw=700)}
  {T(70,130,"正面フライス",TOOLD)}
</g>"""

P_ = [(300,130),(500,130),(500,150),(300,150),(300,170),(500,170),(500,190),(300,190),(300,210),(500,210),(500,230),(300,230),(300,130)]
pd = "M" + " L".join(f"{x},{y}" for x, y in P_)
L = plen(P_)
mill_pocket = f"""
{T(20,28,"上から見た図",SUB)}
<rect x="180" y="55" width="440" height="250" rx="4" fill="{WORK}"/>
<path d="{pd}" fill="none" stroke="{BG}" stroke-width="80" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="{L:.0f}" stroke-dashoffset="{L:.0f}">{an("stroke-dashoffset",f"{L:.0f};0;0","7s","0;.85;1")}</path>
<g><animateMotion dur="7s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;.85;1" calcMode="linear" path="{pd}"/>
  <circle r="40" fill="{TOOL}" opacity=".92"/>
  <g stroke="#bfdbfe" stroke-width="4">{rot(0,0,".4s")}<line x1="-30" y1="0" x2="30" y2="0"/><line x1="0" y1="-30" x2="0" y2="30"/></g>
</g>
<circle cx="526" cy="104" r="24" fill="none" stroke="{NG}" stroke-width="2" stroke-dasharray="5 3"/>
{T(560,84,"内角には工具半径のRが残る",NG,13)}
{T(180,326,"青い円＝エンドミル（上から見た断面）。往復しながら中を削り、最後に輪郭を一周します",SUB,12)}"""

PAGES.append(dict(
    slug="milling", title="フライス加工", sub="ふらいすかこう", en="MILLING", cat="切削加工",
    desc="フライス加工を動きで理解する。平面・ポケット・溝の作り方、内角R、精度と粗さの目安、設計のNG→OK例。",
    lead="回転する刃物（正面フライス・エンドミル）を動かして、平面・溝・ポケットを削る加工です。<strong>角形の部品は、まずフライスで作れるか</strong>を考えます。マシニングセンタなら穴あけ・ねじ立ても同じ段取りでまとめて加工できます。",
    facts=[("使う機械","MACHINE","フライス盤・マシニングセンタ"),("得意な形","GOOD AT","平面・溝・ポケット"),("寸法公差","TOLERANCE","IT7〜9 程度（仕上げ）"),("表面粗さ","ROUGHNESS","Ra 1.6〜3.2 程度（仕上げ）")],
    modes=[
        dict(id="face",name="正面フライス",svg=mill_face,
             text="直径の大きなカッターを回しながら横に送り、広い平面を削ります。カッターの下面に付いた刃（インサート）が、回転ごとに少しずつ削り取ります。",
             point="広い面を全面削ると時間がかかります。相手部品が当たる面だけ削り、ほかは素材のままや逃がしにすると安くなります。"),
        dict(id="pocket",name="エンドミル（ポケット）",svg=mill_pocket,
             text="細長い刃物（エンドミル）の側面と先端で、溝やポケットを削ります。中を往復して削ったあと、輪郭をなぞって仕上げます。",
             point="工具は丸いので、ポケットの内角には工具半径のRが必ず残ります。図面では内角Rを工具半径より少し大きめに指示します。"),
    ],
    terms=[("n","主軸回転数（刃物が回る速さ）"),("f","送り（刃物が進む速さ）"),("ap / ae","軸方向・半径方向の切込み")],
    shapes=[
        ("good","平面・段差","基準面・取付け面など、フライスの基本形です。",f'<path d="M10,50 V20 H60 V32 H110 V50 Z" fill="{WORK}" stroke="{SUB}"/>'),
        ("good","ポケット（内角はR）","工具半径ぶんのRが残る前提で設計します。",f'<rect x="10" y="10" width="100" height="40" fill="{WORK}" stroke="{SUB}"/><rect x="32" y="18" width="56" height="24" rx="7" fill="{FIG}" stroke="{SUB}"/>'),
        ("good","キー溝・長穴","エンドミルの直径がそのまま溝幅になります。",f'<rect x="10" y="15" width="100" height="30" fill="{WORK}" stroke="{SUB}"/><rect x="32" y="25" width="56" height="10" rx="5" fill="{FIG}" stroke="{SUB}"/>'),
        ("good","穴・ねじ穴","マシニングセンタなら同じ段取りで加工でき、位置もそろいます。",f'<rect x="10" y="10" width="100" height="40" fill="{WORK}" stroke="{SUB}"/><circle cx="35" cy="30" r="7" fill="{FIG}" stroke="{SUB}"/><circle cx="85" cy="30" r="7" fill="{FIG}" stroke="{SUB}"/>'),
        ("so","深いポケット・細い溝","工具が細長くなり、たわみ・びびりで時間がかかります。",f'<rect x="10" y="6" width="100" height="48" fill="{WORK}" stroke="{SUB}"/><rect x="55" y="6" width="10" height="42" fill="{FIG}" stroke="{SUB}"/>'),
        ("bad","内角のピン角","丸い工具ではできません。→ ワイヤ放電・形彫り放電",f'<rect x="10" y="10" width="100" height="40" fill="{WORK}" stroke="{SUB}"/><rect x="35" y="18" width="50" height="24" fill="{FIG}" stroke="{NG}" stroke-width="1.5"/><circle cx="35" cy="18" r="5" fill="none" stroke="{NG}"/><circle cx="85" cy="42" r="5" fill="none" stroke="{NG}"/>'),
    ],
    acc=dict(title="精度と表面粗さの目安",head=["加工段階","寸法公差の目安","Raの目安(μm)"],
             rows=[["荒削り","IT11〜12","6.3〜12.5"],["中仕上げ","IT9〜10","3.2〜6.3"],["仕上げ","IT7〜8","1.6〜3.2"],["精密仕上げ","IT6〜7程度","0.8〜1.6"]],
             note='一般的な目安です。機械・工具・材料・加工条件で変わります。さらに平面度や粗さが必要な面は研削で仕上げます。Raの決め方は <a class="js-link-arasa" href="#">表面粗さNAVI</a> へ。'),
    gdt=[("平面度・平行度","good","同じ段取りで削った面どうしは、平行度がそろいやすくなります。"),
         ("位置度・直角度","good","マシニングセンタは座標で位置決めするので、穴位置や面の直角が出しやすい加工です。"),
         ("段取り替えをまたぐ位置関係","so","裏返して反対の面を削ると、基準の取り直しで誤差が入ります。関係の厳しい形状は同じ面から加工できるようにします。")],
    ngok=[
        dict(title="ポケットの角はピン角にできない",
             ng=f'<rect x="20" y="12" width="260" height="110" fill="{WORK}" stroke="{SUB}"/><rect x="70" y="32" width="160" height="70" fill="{FIG}" stroke="{SUB}"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="none" stroke="{NG}" stroke-width="2"/>' for x,y in [(70,32),(230,32),(70,102),(230,102)]) + T(150,142,"図面はピン角、でも工具は丸い",NG,12,"middle"),
             ok=f'<rect x="20" y="12" width="260" height="110" fill="{WORK}" stroke="{SUB}"/><rect x="70" y="32" width="160" height="70" rx="14" fill="{FIG}" stroke="{SUB}"/>' + T(236,30,"R6",OK,12) + T(150,142,"内角Rを工具半径より少し大きく指示",OK,12,"middle"),
             ngc="内角を R0（ピン角）で描くと、そのままでは加工できません。工具半径ぶんのRが残るか、放電加工など別の工程が必要になります。",
             okc="内角は「R6」のように、使う工具の半径より少し大きいRで指示します（φ10の工具ならR5より大きく）。工具が角で止まらず、きれいに速く削れます。"),
        dict(title="深くて狭いポケットは削れない",
             ng=f'<rect x="40" y="25" width="220" height="110" fill="{WORK}" stroke="{SUB}"/><rect x="138" y="25" width="24" height="95" fill="{FIG}" stroke="{SUB}"/><rect x="143" y="0" width="14" height="110" fill="{TOOL}"/><path d="M150,40 Q160,80 166,108" fill="none" stroke="{NG}" stroke-width="2" stroke-dasharray="4 3"/>' + T(176,70,"細長い工具が",NG,12) + T(176,86,"たわむ",NG,12),
             ok=f'<rect x="40" y="25" width="220" height="110" fill="{WORK}" stroke="{SUB}"/><rect x="110" y="25" width="80" height="45" rx="8" fill="{FIG}" stroke="{SUB}"/><rect x="128" y="0" width="44" height="62" fill="{TOOL}"/>' + T(150,100,"浅く・広く → 太く短い工具で削れる",OK,12,"middle"),
             ngc="深さが工具径の何倍もあるポケットは、細長い工具で少しずつ削るしかなく、たわみ・びびりで時間も精度も悪くなります。",
             okc="深さを抑える、幅や内角Rを大きくして太い工具を使えるようにする、などで加工が楽になります。深さは工具径の3倍程度までがひとつの目安です。"),
    ],
    checks=[("内角のR","ポケットや段の隅に残るRの最大値を決めておきます。"),("削る面・素材のままの面","全部削るか、黒皮・素材のままでよい面があるかを区別します。"),("基準面（データム）","どの面を基準に位置や寸法を測るかを決めます。"),("ねじ穴の深さ","ねじ深さと下穴深さを分けて指示します。"),("角の面取り","指示がない角の面取りを注記でまとめます。")],
    notes=[("指示なき角部はC0.5、隅部はR1以下とする。","工具半径ぶんのRが残ることを許容する書き方"),("普通公差はJIS B 0405-mによる。","中級（m）"),("指示なき面の表面粗さはRa 6.3とする。","中仕上げで達成できる値")],
    cost=dict(example="アルミのブロック（100×60×20mm程度）",
              lot=[("1個（試作）",4,"プログラム作成と段取りを1個で負担する"),("10個",3,"段取りの手間を10個で分け合える"),("100個",2,"治具を作り、加工時間が値段の中心になる"),("1,000個以上",1,"多数個取りの治具や専用機で効率化できる")],
              factors=[("基準：外形と平面だけ",1,0,"片面からの加工で済む"),("ポケット・溝を追加",1,1,"工具交換と加工時間が増える"),("複数の面から加工",1,1,"段取り替えと基準の取り直しが必要"),("深いポケット・細い溝",1,2,"細い工具で何回にも分けて削る"),("内角ピン角・厳しい平面度",1,2,"放電加工や研削の工程が追加になる")],
              note="材料費も別にかかります。ブロックから削り出すため、削る量が多い形ほど材料のムダと加工時間が増えます。"),
))

# ============================================================ 穴加工
dclip = f'<clipPath id="dclip"><rect x="-20" y="-200" width="40" height="190"/></clipPath>'
flutes = "".join(f'<line x1="-20" y1="{k}" x2="20" y2="{k+16}"/>' for k in range(-230, 10, 24))
drill_tool = f"""<rect x="-14" y="-240" width="28" height="42" fill="{TOOLD}"/>
  <rect x="-20" y="-200" width="40" height="188" fill="{TOOL}"/><polygon points="-20,-12 20,-12 0,0" fill="{TOOL}"/>
  <g clip-path="url(#dclip)" stroke="#bfdbfe" stroke-width="3"><g>{mv("0 0;0 24",".3s")}{flutes}</g></g>"""
def hole_vals(d):
    return f"380,150 420,150 420,{150+d} 400,{162+d} 380,{150+d}"
drill_scene = f"""<defs>{dclip}</defs>
{T(20,28,"断面図",SUB)}
<rect x="220" y="150" width="360" height="150" fill="{WORK}"/>
<polygon fill="{BG}" points="{hole_vals(-12)}"><animate attributeName="points" values="{hole_vals(-12)};{hole_vals(-12)};{hole_vals(110)};{hole_vals(110)};{hole_vals(-12)}" keyTimes="0;.174;.6;.95;1" dur="4.5s" repeatCount="indefinite"/></polygon>
<g opacity="0">{an("opacity","0;0;1;1;0;0","4.5s","0;.17;.2;.58;.6;1")}
  {''.join(f'<path d="M0,0 q5,-8 10,-2 q5,6 10,0" fill="none" stroke="{CHIP}" stroke-width="2"><animateTransform attributeName="transform" type="translate" values="{x} 148;{x+dx} 90" dur=".7s" begin="-{b}s" repeatCount="indefinite"/></path>' for x,dx,b in [(422,40,0),(360,-30,.25),(425,20,.5)])}
</g>
<g>{mv("400 100;400 272;400 100;400 100","4.5s","0;.6;.85;1")}{drill_tool}</g>
<g opacity="0">{an("opacity","0;0;1;1;0","4.5s","0;.6;.62;.95;1")}{A(520,300,412,276,"ink",1.5)}{T(526,306,"ドリル先端の形（118°など）が底に残る",INK,13)}</g>
{T(230,140,"工作物")}"""

ream_tool = f"""<rect x="-14" y="-230" width="28" height="50" fill="{TOOLD}"/><rect x="-20" y="-180" width="40" height="176" fill="{TOOL}"/>
  <polygon points="-20,-4 20,-4 16,0 -16,0" fill="{TOOL}"/>
  <g stroke="#bfdbfe" stroke-width="3">{''.join(f'<line y1="-176" y2="-8">{an("x1",f"{a};{a+10}",".25s")}{an("x2",f"{a};{a+10}",".25s")}</line>' for a in (-16,-4,8))}</g>"""
ream_scene = f"""{T(20,28,"断面図",SUB)}
<rect x="220" y="150" width="360" height="150" fill="{WORK}"/>
<polygon fill="{BG}" points="384,150 416,150 416,262 400,272 384,262"/>
<rect x="380" y="150" width="40" fill="{BG}">{an("height","0;0;108;108;0","4.5s","0;.1;.6;.95;1")}</rect>
<g>{mv("400 110;400 150;400 258;400 110;400 110","4.5s","0;.1;.6;.85;1")}{ream_tool}</g>
{T(230,140,"下穴（ドリル）")}{T(400,326,"下穴を、直径でわずか（0.1〜0.3mm程度）だけ削って、寸法と面をととのえる",SUB,13,"middle")}"""

lz = vzig(384, -7, 150, 246, 8); rz = vzig(416, 7, 150, 246, 8)
tap_body = "".join([])
tz_l = " ".join(f"{(-23 if i%2==0 else -16)},{-170+i*4}" for i in range(0, 43))
tz_r = " ".join(f"{(23 if i%2==0 else 16)},{-170+i*4}" for i in reversed(range(0, 43)))
tap_scene = f"""<defs><clipPath id="tclip"><rect x="360" y="150" width="80">{an("height","0;0;100;100;0","5s","0;.08;.5;.95;1")}</rect></clipPath></defs>
{T(20,28,"断面図",SUB)}
<rect x="220" y="150" width="360" height="150" fill="{WORK}"/>
<polygon fill="{BG}" points="384,150 416,150 416,262 400,272 384,262"/>
<g clip-path="url(#tclip)"><polygon fill="{BG}" stroke="{WORKS}" points="384,150 {lz} 384,250"/><polygon fill="{BG}" stroke="{WORKS}" points="416,150 {rz} 416,250"/></g>
<g>{mv("400 140;400 150;400 250;400 250;400 140;400 140","5s","0;.08;.5;.55;.9;1")}
  <rect x="-12" y="-230" width="24" height="60" fill="{TOOLD}"/><polygon points="{tz_l} {tz_r}" fill="{TOOL}"/></g>
{T(230,140,"下穴")}{T(600,190,"正転でねじ込みながら",INK)}{T(600,210,"ねじ山を刻み、",INK)}{T(600,230,"逆転して抜く",INK)}"""

PAGES.append(dict(
    slug="drilling", title="穴加工", sub="ドリル・リーマ・タップ", en="DRILLING / REAMING / TAPPING", cat="切削加工",
    desc="穴加工（ドリル・リーマ・タップ）を動きで理解する。止まり穴の底、下穴深さ、はめあい穴の指示、設計のNG→OK例。",
    lead="ドリルで穴をあけ、必要に応じてリーマで精度を出し、タップでめねじを切ります。<strong>穴は部品の中でいちばん数が多い形</strong>なので、指示の仕方ひとつで加工時間とコストが大きく変わります。",
    facts=[("使う機械","MACHINE","ボール盤・マシニングセンタ・旋盤"),("得意な形","GOOD AT","丸い穴・めねじ・座ぐり"),("寸法公差","TOLERANCE","ドリル IT11〜12／リーマ IT7"),("表面粗さ","ROUGHNESS","ドリル Ra 6.3〜／リーマ Ra 0.8〜1.6")],
    modes=[
        dict(id="drill",name="ドリル",svg=drill_scene,
             text="らせん状の溝が付いたドリルを回しながら押し込み、穴をあけます。削りくずは溝を通って外へ出ていきます。",
             point="止まり穴の底は平らにならず、ドリル先端の円すい形（先端角118°など）が残ります。図面でも底は円すいで描きます。"),
        dict(id="ream",name="リーマ",svg=ream_scene,
             text="ドリルであけた下穴に、刃がまっすぐ並んだリーマを通して、穴径と内面をととのえます。",
             point="ピンやシャフトをはめる穴（φ8H7など）はリーマ仕上げが基本です。はめあい公差を指示した穴だけリーマにすると、コストを抑えられます。"),
        dict(id="tap",name="タップ",svg=tap_scene,
             text="下穴にタップをねじ込みながら、内側にねじ山（めねじ）を刻みます。",
             point="止まり穴のめねじは、タップの先端が食い付く部分と切りくずのたまり場が必要です。下穴はねじ深さより深くします。"),
    ],
    shapes=[
        ("good","通し穴","いちばん簡単で安い穴です。",f'<rect x="10" y="10" width="100" height="40" fill="{WORK}" stroke="{SUB}"/><rect x="52" y="10" width="16" height="40" fill="{FIG}" stroke="{SUB}"/>'),
        ("good","止まり穴","底にはドリルの円すい形が残ります。",f'<rect x="10" y="10" width="100" height="40" fill="{WORK}" stroke="{SUB}"/><polygon points="52,10 68,10 68,34 60,42 52,34" fill="{FIG}" stroke="{SUB}"/>'),
        ("good","めねじ","タップで加工。下穴径はねじの呼びで決まります。",f'<rect x="10" y="10" width="100" height="40" fill="{WORK}" stroke="{SUB}"/><polygon points="52,10 {vzig(52,-3,10,38,6)} 52,38 60,46 68,38 {vzig(68,3,10,38,6).split()[-1]} 68,10" fill="{FIG}" stroke="{SUB}"/>'),
        ("good","座ぐり・皿もみ","ボルトの頭を沈める段付きの穴です。",f'<rect x="10" y="10" width="100" height="40" fill="{WORK}" stroke="{SUB}"/><polygon points="46,10 74,10 74,22 67,22 67,50 53,50 53,22 46,22" fill="{FIG}" stroke="{SUB}"/>'),
        ("so","深穴","深さが直径の5倍を超えると、曲がりや切りくず詰まりが起きやすくなります。",f'<rect x="10" y="4" width="100" height="52" fill="{WORK}" stroke="{SUB}"/><rect x="56" y="4" width="8" height="48" fill="{FIG}" stroke="{SUB}"/>'),
        ("bad","斜面・曲面への穴","ドリルが滑って位置がずれます。→ 平らな座を作る",f'<path d="M10,52 V30 L110,10 V52 Z" fill="{WORK}" stroke="{SUB}"/><line x1="60" y1="0" x2="60" y2="24" stroke="{NG}" stroke-width="3"/>'),
    ],
    acc=dict(title="精度と表面粗さの目安",head=["加工方法","寸法公差の目安","Raの目安(μm)"],
             rows=[["ドリル","IT11〜13","6.3〜12.5"],["ドリル→リーマ","IT7〜8","0.8〜1.6"],["ボーリング（中ぐり）","IT7〜8","1.6〜3.2"],["タップ（めねじ）","6H など（ねじの等級）","—"]],
             note='一般的な目安です。穴径・深さ・材料で変わります。はめあい穴（H7など）はリーマかボーリングで仕上げます。'),
    gdt=[("位置度","good","マシニングセンタは座標で位置決めするので、穴どうしの位置関係が出しやすい加工です。"),
         ("段付き穴の同軸度","good","同じ段取りで続けて加工すれば、段付き穴の軸心はそろいます。"),
         ("深い穴の直角度・真直度","so","ドリルが長いと、先端が逃げて穴が曲がることがあります。")],
    ngok=[
        dict(title="止まり穴の底とねじ深さ",
             ng=f'<rect x="60" y="15" width="180" height="115" fill="{WORK}" stroke="{SUB}"/><rect x="130" y="15" width="40" height="75" fill="{FIG}" stroke="{SUB}"/><polyline points="{vzig(130,-5,15,90,10)}" fill="none" stroke="{NG}" stroke-width="2"/><polyline points="{vzig(170,5,15,90,10)}" fill="none" stroke="{NG}" stroke-width="2"/>' + T(150,145,"底は平ら・ねじ深さ＝下穴深さ",NG,12,"middle"),
             ok=f'<rect x="60" y="15" width="180" height="115" fill="{WORK}" stroke="{SUB}"/><polygon points="130,15 170,15 170,100 150,112 130,100" fill="{FIG}" stroke="{SUB}"/><polyline points="{vzig(130,-5,15,70,10)}" fill="none" stroke="{OK}" stroke-width="2"/><polyline points="{vzig(170,5,15,70,10)}" fill="none" stroke="{OK}" stroke-width="2"/>' + f'<line x1="190" y1="15" x2="190" y2="70" stroke="{OK}" marker-start="url(#ah-ok)" marker-end="url(#ah-ok)"/><line x1="252" y1="15" x2="252" y2="100" stroke="{INK}" marker-start="url(#ah-ink)" marker-end="url(#ah-ink)"/>' + T(196,40,"ねじ",OK,11) + T(196,54,"深さ",OK,11) + T(258,56,"下穴",INK,11) + T(258,70,"深さ",INK,11),
             ngc="ねじ深さと下穴深さを同じにすると、タップの先端（食い付き部）が入る余裕がなく、必要な深さまでねじが切れません。底を平らに描くのも実際の形と違います。",
             okc="下穴はねじ深さより数ピッチ以上深くし、底は円すいで描きます。例：M6×1 ねじ深さ12・下穴深さ15。"),
        dict(title="斜面に直接穴をあけない",
             ng=f'<polygon points="40,135 40,72 260,32 260,135" fill="{WORK}" stroke="{SUB}"/><rect x="140" y="0" width="20" height="42" fill="{TOOL}"/><polygon points="140,42 160,42 150,52" fill="{TOOL}"/>' + A(152,62,186,54,"ng") + T(150,120,"ドリルが滑り、位置がずれる・折れる",NG,12,"middle"),
             ok=f'<polygon points="40,135 40,72 120,57.5 120,60 180,60 180,46.5 260,32 260,135" fill="{WORK}" stroke="{SUB}"/><rect x="140" y="0" width="20" height="46" fill="{TOOL}"/><polygon points="140,46 160,46 150,56" fill="{TOOL}"/>' + T(150,120,"座ぐりで平らな座を作ってからあける",OK,12,"middle"),
             ngc="斜面や曲面に直接ドリルを当てると、片側だけが当たって滑り、穴位置がずれたりドリルが折れたりします。",
             okc="エンドミルで平らな座（座ぐり）を作ってから穴をあけます。図面にも座を描いておくと、加工者が迷いません。"),
    ],
    checks=[("通し穴か止まり穴か","止まり穴なら穴の深さも指示します。"),("ねじ深さと下穴深さ","めねじは2つの深さを分けて書きます。"),("はめあい穴の公差","ピン・軸受の穴はH7などで指示し、リーマ仕上げになります。"),("穴位置の基準","位置度やデータムで、どこからの位置かを決めます。"),("交差穴のバリ","穴が交わる部分のバリの扱いを指示します。")],
    notes=[("M6×1 ねじ深さ12、下穴深さ15","下穴はねじ深さより深く"),("φ8H7 貫通（リーマ仕上げ）","はめあい穴は公差で指示"),("指示なき穴の入口面取りはC0.3とする。","バリ取りを兼ねる"),("交差穴部はバリなきこと。","見えない内部のバリは要注意")],
    notes_title="図面指示の例",
    cost=dict(example="アルミのブロックに穴を10か所程度",
              lot=[("1個（試作）",3,"プログラム作成と段取りを1個で負担する"),("10個",2,"段取りを分け合える"),("100個",2,"治具で位置決めを早くできる"),("1,000個以上",1,"専用機・多軸ヘッドで同時に加工できる")],
              factors=[("基準：通し穴（ドリルのみ）",1,0,"工具1本で終わる"),("めねじを追加",1,1,"下穴＋タップで工程が増える"),("はめあい穴（H7）",1,1,"リーマ仕上げと検査が増える"),("深穴（直径の5倍超など）",1,2,"何回にも分けて削る・専用ドリルが必要"),("斜面・曲面への穴",1,1,"座ぐりや治具が必要になる")],
              note="穴の数・種類（径の種類）が多いほど、工具交換が増えます。同じ径・同じねじにそろえると安くなります。"),
))

# ============================================================ 歯切り
gp = gear_path(400, 222, 84, 14, 30)
hob_lines = "".join(f'<line x1="{x}" y1="116" x2="{x+12}" y2="68"/>' for x in range(240, 560, 18))
hob_scene = f"""<defs><clipPath id="hclip"><rect x="260" y="70" width="280" height="44" rx="6"/></clipPath></defs>
<g>{rot(400,222,"24s")}<path d="{gp}" fill="{WORK}" stroke="{WORKS}"/><circle cx="400" cy="222" r="22" fill="{BG}" stroke="{WORKS}"/></g>
<g transform="rotate(-4 400 92)">
  <rect x="220" y="84" width="40" height="16" fill="{TOOLD}"/><rect x="540" y="84" width="40" height="16" fill="{TOOLD}"/>
  <rect x="260" y="70" width="280" height="44" rx="6" fill="{TOOL}"/>
  <g clip-path="url(#hclip)" stroke="#bfdbfe" stroke-width="4"><g>{mv("0 0;18 0",".35s")}{hob_lines}</g></g>
</g>
{sparks(400,124,3)}
{T(560,70,"ホブ（ねじ状の刃物）",TOOLD)}{T(500,300,"歯車の素材",INK)}
{T(20,30,"ホブと素材が、かみ合う歯車のように同期して回りながら歯を削る",SUB)}"""
g1 = gear_path(300, 185, 78, 12, 26); g2 = gear_path(300 + 78 + 44 + 12, 185, 44, 10, 14)
shaper_scene = f"""
<g>{rot(300,185,"13s")}<path d="{g1}" fill="{WORK}" stroke="{WORKS}"/><circle cx="300" cy="185" r="20" fill="{BG}" stroke="{WORKS}"/></g>
<g>{rot(434,185,"7s",True)}<path d="{g2}" fill="{TOOL}"/><circle cx="434" cy="185" r="10" fill="{TOOLD}"/></g>
{T(20,30,"上から見た図",SUB)}{T(434,260,"ピニオンカッター",TOOLD,13,"middle")}{T(300,300,"歯車の素材",INK,13,"middle")}
<rect x="580" y="70" width="190" height="220" rx="8" fill="#fff" stroke="#dcd6ca"/>
{T(594,94,"横から見ると…",SUB,12)}
<rect x="600" y="170" width="150" height="70" fill="{WORK}"/>
<rect x="690" y="80" width="20" height="60" fill="{TOOLD}"/>
<rect x="680" fill="{TOOL}" width="40" height="40">{an("y","120;205;120","1s")}</rect>
{A(740,130,740,195,"ink",2)}{T(600,268,"上下に往復しながら削る",INK,12)}"""

PAGES.append(dict(
    slug="gear-cutting", title="歯切り", sub="はぎり", en="GEAR CUTTING", cat="切削加工",
    desc="歯切り（ホブ切り・ギヤシェーピング）を動きで理解する。歯車の図面に必要な要目表、段との逃げ、精度とコストの目安。",
    lead="歯車の歯を、ホブやピニオンカッターなどの専用工具で削り出す加工です。歯の形は工具で決まるので、<strong>図面には歯の絵ではなく「要目表」で歯車の仕様を書く</strong>のが基本です。",
    facts=[("使う機械","MACHINE","ホブ盤・ギヤシェーパ・歯車研削盤"),("得意な形","GOOD AT","平歯車・はすば歯車・スプライン"),("精度","ACCURACY","JIS B 1702 の精度等級で指示"),("表面粗さ","ROUGHNESS","Ra 1.6〜3.2 程度（ホブ切り）")],
    modes=[
        dict(id="hob",name="ホブ切り",svg=hob_scene,
             text="ねじのような形をした刃物（ホブ）と歯車の素材を、かみ合う歯車のように同期させて回し、ホブを歯幅方向に送って歯を削ります。",
             point="ホブは歯幅の外まで抜ける必要があります。歯車のすぐ横に大きな段やフランジがあると、ホブが当たって削れません。"),
        dict(id="shaper",name="ギヤシェーピング",svg=shaper_scene,
             text="歯車の形をしたカッターを上下に往復させながら、素材と一緒に回して歯を削ります。",
             point="内歯車や、段のすぐ横の歯車など、ホブでは削れない形に使います。カッターが抜けるための小さな逃げ溝は必要です。"),
    ],
    terms=[("m","モジュール（歯の大きさ）"),("z","歯数"),("α","圧力角（一般に20°）")],
    shapes=[
        ("good","平歯車","いちばん基本的な歯車です。",f'<path d="{gear_path(60,30,18,5,14)}" fill="{WORK}" stroke="{SUB}"/><circle cx="60" cy="30" r="6" fill="{FIG}" stroke="{SUB}"/>'),
        ("good","はすば歯車","歯がねじれていて、静かに回ります。",f'<rect x="30" y="10" width="60" height="40" fill="{WORK}" stroke="{SUB}"/>' + "".join(f'<line x1="{x}" y1="10" x2="{x+10}" y2="50" stroke="{SUB}"/>' for x in range(32,84,8))),
        ("good","スプライン軸","軸と穴を回り止めする歯形です。",f'<path d="{gear_path(60,30,16,5,10)}" fill="{WORK}" stroke="{SUB}"/>'),
        ("so","内歯車","ホブでは削れません。→ ギヤシェーパ",f'<circle cx="60" cy="30" r="27" fill="{WORK}" stroke="{SUB}"/><path d="{gear_path(60,30,16,4,16)}" fill="{FIG}" stroke="{SUB}"/>'),
        ("so","段のすぐ横の歯車","ホブの逃げがないと削れません。",f'<path d="M10,52 V8 H30 V18 H90 V42 H30 V52 Z" fill="{WORK}" stroke="{SUB}"/>' + "".join(f'<line x1="{x}" y1="18" x2="{x}" y2="42" stroke="{SUB}"/>' for x in range(36,90,6))),
        ("bad","かさ歯車","軸が交わる歯車は専用の歯切り盤が必要です。",f'<polygon points="30,50 90,50 75,12 45,12" fill="{WORK}" stroke="{SUB}"/>' + "".join(f'<line x1="{30+i*8}" y1="50" x2="{45+i*4.3:.0f}" y2="12" stroke="{SUB}"/>' for i in range(8))),
    ],
    acc=dict(title="精度と表面粗さの目安",head=["加工方法","精度の目安","Raの目安(μm)"],num=False,
             rows=[["ホブ切り・シェーピング","一般的な動力伝達用","1.6〜3.2"],["シェービング（仕上げ）","ホブ切りより向上","0.8〜1.6"],["歯車研削","高精度・焼入れ後も可","0.4〜0.8"]],
             note="歯車の精度は、JIS B 1702-1（円筒歯車の精度等級）などの等級で指示します。等級は用途・回転数・騒音の要求から、加工先と相談して決めます。"),
    gdt=[("取付け穴と歯の振れ","good","穴を基準に歯切りするので、穴に対する歯の振れ（円周振れ）を管理しやすい加工です。"),
         ("歯形・歯すじ・ピッチ","good","これらは幾何公差ではなく、歯車の精度等級でまとめて指示します。"),
         ("熱処理後のひずみ","so","焼入れで歯がゆがみます。高精度が必要なら、焼入れ後に歯車研削で仕上げます。")],
    ngok=[
        dict(title="ホブが抜ける逃げが必要",
             ng=f'<line x1="10" y1="120" x2="290" y2="120" stroke="{WORKS}" stroke-dasharray="10 3 2 3"/><rect x="40" y="10" width="40" height="110" fill="{WORK}" stroke="{SUB}"/><rect x="80" y="40" width="80" height="80" fill="{WORK}" stroke="{SUB}"/>' + "".join(f'<line x1="{x}" y1="40" x2="{x}" y2="120" stroke="{SUB}"/>' for x in range(86,160,8)) + f'<rect x="160" y="80" width="120" height="40" fill="{WORK}" stroke="{SUB}"/><circle cx="92" cy="20" r="26" fill="{TOOL}" opacity=".85"/><circle cx="74" cy="22" r="9" fill="none" stroke="{NG}" stroke-width="2"/>' + T(150,142,"ホブがフランジに当たる",NG,12,"middle"),
             ok=f'<line x1="10" y1="120" x2="290" y2="120" stroke="{WORKS}" stroke-dasharray="10 3 2 3"/><rect x="10" y="10" width="40" height="110" fill="{WORK}" stroke="{SUB}"/><rect x="50" y="80" width="30" height="40" fill="{WORK}" stroke="{SUB}"/><rect x="80" y="40" width="80" height="80" fill="{WORK}" stroke="{SUB}"/>' + "".join(f'<line x1="{x}" y1="40" x2="{x}" y2="120" stroke="{SUB}"/>' for x in range(86,160,8)) + f'<rect x="160" y="80" width="120" height="40" fill="{WORK}" stroke="{SUB}"/><circle cx="84" cy="20" r="26" fill="{TOOL}" opacity=".85"/>' + T(150,142,"段との間にホブの逃げを設ける",OK,12,"middle"),
             ngc="歯車のすぐ横に大きな段やフランジがあると、ホブが歯幅の外へ抜けられず、端まで歯を削れません。",
             okc="歯車と段の間に、ホブが抜けるだけの距離（逃げ）をとります。必要な距離はホブの外径で決まるので、加工先に確認します。"),
        dict(title="歯の形は絵ではなく要目表で",
             ng=f'<path d="{gear_path(150,72,48,10,20)}" fill="{WORK}" stroke="{SUB}"/><circle cx="150" cy="72" r="14" fill="{FIG}" stroke="{SUB}"/>' + T(150,145,"歯の形を絵で描いただけ",NG,12,"middle"),
             ok=f'<path d="{gear_path(70,72,40,9,18)}" fill="{WORK}" stroke="{SUB}"/><circle cx="70" cy="72" r="12" fill="{FIG}" stroke="{SUB}"/><rect x="140" y="12" width="148" height="122" fill="#fff" stroke="{INK}"/>' + "".join(T(148,32+i*20,t,INK,11) for i,t in enumerate(["モジュール　2","歯数　30","圧力角　20°","転位係数　0","精度　JIS B 1702-1","歯形　並歯"])) + "".join(f'<line x1="140" y1="{38+i*20}" x2="288" y2="{38+i*20}" stroke="#dcd6ca"/>' for i in range(5)),
             ngc="歯の形を絵で描いても、加工者は歯車の仕様を読み取れません。モジュールなどが分からないと、工具も選べません。",
             okc="図面には要目表を付け、モジュール・歯数・圧力角・転位係数・精度等級などを書きます。歯は歯先円・基準円などを線で示すだけで足ります。"),
    ],
    checks=[("要目表","モジュール・歯数・圧力角・転位係数・精度を表で書きます。"),("精度等級","用途に必要な等級を、加工先と相談して決めます。"),("熱処理と仕上げの順番","焼入れの有無と、焼入れ後に研削するかを決めます。"),("基準（穴か軸か）","何を基準に歯の振れを測るかを決めます。"),("歯端の面取り","歯の角の面取り（バリ取り）を指示します。")],
    notes=[("要目表：m2、z30、α20°、転位係数0","工具の選定に必要な基本情報"),("精度：JIS B 1702-1 による（等級は別途指示）","用途で等級を決める"),("歯面は高周波焼入れ後、歯車研削とする。","熱処理と仕上げの順番"),("歯端はC0.5の面取りとする。","かみ合い時の欠けを防ぐ")],
    cost=dict(example="鋼の平歯車（モジュール2・歯数30程度）",
              lot=[("1個（試作）",5,"段取りと工具の準備を1個で負担する"),("10個",4,"段取りを分け合える"),("100個",2,"連続して歯切りできる"),("1,000個以上",1,"専用の治具・自動化で安くなる")],
              factors=[("基準：標準モジュールの平歯車",1,0,"手持ちのホブで削れる"),("はすば歯車",1,1,"機械の設定と検査が増える"),("内歯車・段の近くの歯車",1,1,"ギヤシェーパでの加工になる"),("焼入れ後の歯車研削",1,2,"研削と検査の工程が追加になる"),("特殊なモジュール・歯形",1,3,"専用のホブ・カッターを作る必要がある")],
              note="モジュールは規格の標準値（1、1.5、2、2.5、3…）から選ぶと、手持ちの工具が使えて安くなります。"),
))

# ============================================================ 研削
surf_scene = f"""
<g>{mv("-120 0;120 0;-120 0","4s")}
  <rect x="140" y="250" width="520" height="18" fill="{DARK}"/>
  <rect x="260" y="200" width="280" height="50" fill="{WORK}"/>{T(276,232,"工作物")}
</g>
<rect x="388" y="20" width="24" height="50" fill="{TOOLD}"/>
<circle cx="400" cy="130" r="70" fill="{TOOL}"/>
<circle cx="400" cy="130" r="52" fill="none" stroke="#bfdbfe" stroke-width="5" stroke-dasharray="10 10">{rot(400,130,".7s")}</circle>
<circle cx="400" cy="130" r="14" fill="{TOOLD}"/>
<g>{''.join(f'<line x1="410" y1="199" x2="{410+dx}" y2="{199+dy}" stroke="{CHIP}" stroke-width="2" stroke-linecap="round">{an("opacity","1;0;1",".2s",begin=f"-{i*.05}s")}</line>' for i,(dx,dy) in enumerate([(40,-14),(54,-4),(30,-24),(60,6)]))}</g>
{T(480,80,"砥石",TOOLD)}
<line x1="330" y1="310" x2="470" y2="310" stroke="{INK}" stroke-width="2" marker-start="url(#ah-ink)" marker-end="url(#ah-ink)"/>{T(400,332,"テーブルが左右に往復",INK,13,"middle")}"""
cyl_scene = f"""
<line x1="70" y1="170" x2="730" y2="170" stroke="{WORKS}" stroke-dasharray="16 4 2 4"/>
<polygon points="110,140 150,170 110,200" fill="{DARK}"/><rect x="60" y="130" width="50" height="80" fill="{DARK}"/>
<polygon points="690,140 650,170 690,200" fill="{DARK}"/><rect x="690" y="130" width="50" height="80" fill="{DARK}"/>
<rect x="150" y="125" width="500" height="90" fill="{WORK}"/>
<g stroke="{WORKS}" stroke-width="1.4">{''.join(f'<line x1="150" x2="650" y1="127" y2="127">{an("y1","127;213",".8s",begin=f"-{b}s")}{an("y2","127;213",".8s",begin=f"-{b}s")}</line>' for b in (0,.27,.53))}</g>
<g>{mv("200 0;600 0;200 0","5s")}
  <rect x="-35" y="-10" width="70" height="135" fill="{TOOL}"/>
  <g stroke="#bfdbfe" stroke-width="3">{''.join(f'<line x1="-35" x2="35" y1="0" y2="0">{an("y1","-10;125",".5s",begin=f"-{b}s")}{an("y2","-10;125",".5s",begin=f"-{b}s")}</line>' for b in (0,.17,.33))}</g>
  {''.join(f'<line x1="-36" y1="124" x2="{-36-dx}" y2="{124-dy}" stroke="{CHIP}" stroke-width="2">{an("opacity","1;0;1",".2s",begin=f"-{i*.06}s")}</line>' for i,(dx,dy) in enumerate([(30,10),(38,2),(24,18)]))}
</g>
{T(160,250,"工作物（センタで支えて回す）")}{T(20,30,"砥石も工作物も回り、砥石が軸方向に往復して円筒面を仕上げる",SUB)}"""

PAGES.append(dict(
    slug="grinding", title="研削", sub="けんさく", en="GRINDING", cat="研削・特殊加工",
    desc="研削（平面研削・円筒研削）を動きで理解する。研削逃げ溝、研削面の指示、精度と粗さの目安、コスト。",
    lead="高速で回る砥石で、少しずつ削って高い精度と滑らかな面に仕上げる加工です。焼入れした硬い部品も削れます。<strong>研削は「必要な面だけ」に指示する</strong>のがコストを抑えるコツです。",
    facts=[("使う機械","MACHINE","平面研削盤・円筒研削盤・内面研削盤"),("得意な形","GOOD AT","高精度な平面・円筒"),("寸法公差","TOLERANCE","IT5〜6 程度"),("表面粗さ","ROUGHNESS","Ra 0.2〜0.8 程度")],
    modes=[
        dict(id="surface",name="平面研削",svg=surf_scene,
             text="回る砥石の下で、工作物を載せたテーブルを往復させ、平面を少しずつ削ります。1回に削る量はとても少なく、数µm〜数十µmです。",
             point="平面度・平行度が厳しい面や、焼入れ後の面の仕上げに使います。研削するのは必要な面だけにします。"),
        dict(id="cylindrical",name="円筒研削",svg=cyl_scene,
             text="工作物を両端のセンタで支えて回し、回転する砥石を当てて円筒面を仕上げます。",
             point="軸受やシールがはまる面など、はめあい公差の厳しい直径に使います。段の隅には研削逃げ溝が必要です。"),
    ],
    shapes=[
        ("good","平面（平面度・平行度）","ブロックや板の基準面を高精度に仕上げます。",f'<rect x="10" y="20" width="100" height="30" fill="{WORK}" stroke="{SUB}"/><line x1="10" y1="20" x2="110" y2="20" stroke="{OK}" stroke-width="3"/>'),
        ("good","はめあい部の円筒","軸受がはまる直径などに使います。",f'<path d="M10,22 H40 V16 H80 V22 H110 V38 H80 V44 H40 V38 H10 Z" fill="{WORK}" stroke="{SUB}"/><line x1="40" y1="16" x2="80" y2="16" stroke="{OK}" stroke-width="3"/><line x1="40" y1="44" x2="80" y2="44" stroke="{OK}" stroke-width="3"/>'),
        ("good","焼入れ後の仕上げ","切削では削りにくい硬い材料も削れます。",f'<rect x="20" y="14" width="80" height="32" fill="{WORK}" stroke="{SUB}"/>' + T(60,35,"HRC58",INK,12,"middle")),
        ("good","内径","内面研削盤で、穴を高精度に仕上げます。",f'<rect x="10" y="10" width="100" height="40" fill="{WORK}" stroke="{SUB}"/><rect x="10" y="20" width="100" height="20" fill="{FIG}" stroke="{SUB}"/><line x1="10" y1="20" x2="110" y2="20" stroke="{OK}" stroke-width="2.5"/>'),
        ("so","段の隅","砥石の角は丸くなるので、隅まで研削するには逃げ溝が必要です。",f'<path d="M10,52 V14 H55 V34 H110 V52 Z" fill="{WORK}" stroke="{SUB}"/><circle cx="55" cy="34" r="6" fill="none" stroke="{NG}" stroke-width="1.5"/>'),
        ("bad","複雑な3次元形状","砥石が届く単純な面に向いています。→ 放電・研磨",f'<path d="M10,52 V30 Q30,10 50,30 T90,26 T110,30 V52 Z" fill="{WORK}" stroke="{SUB}"/>'),
    ],
    acc=dict(title="精度と表面粗さの目安",head=["加工方法","寸法・形状の目安","Raの目安(μm)"],
             rows=[["平面研削","平行度・寸法 数µm〜10µm程度","0.2〜0.8"],["円筒研削","IT5〜6","0.2〜0.8"],["内面研削","IT6〜7","0.4〜0.8"]],
             note='一般的な目安です。機械・砥石・条件で変わります。これより細かい粗さが必要な面は、ホーニング・ラッピングなどの精密仕上げを使います。Raの決め方は <a class="js-link-arasa" href="#">表面粗さNAVI</a> へ。'),
    gdt=[("平面度・平行度","good","平面研削は、厳しい平面度・平行度を出すための代表的な加工です。"),
         ("真円度・円筒度・同軸度","good","センタで支えて研削すると、複数の直径の同軸度がそろいます。"),
         ("肩の端面との直角度","so","円筒面と肩の端面を同時に仕上げるには、砥石の形や段取りの工夫が必要です。")],
    ngok=[
        dict(title="隅には研削逃げ溝",
             ng=f'<line x1="10" y1="132" x2="290" y2="132" stroke="{WORKS}" stroke-dasharray="10 3 2 3"/><path d="M20,132 V40 H150 V80 H280 V132 Z" fill="{WORK}" stroke="{SUB}"/><rect x="152" y="14" width="60" height="66" rx="10" fill="{TOOL}" opacity=".9"/><circle cx="152" cy="78" r="12" fill="none" stroke="{NG}" stroke-width="2"/>' + T(150,112,"砥石の角が丸く、隅まで削れない",NG,12,"middle"),
             ok=f'<line x1="10" y1="132" x2="290" y2="132" stroke="{WORKS}" stroke-dasharray="10 3 2 3"/><path d="M20,132 V40 H150 V90 H164 V80 H280 V132 Z" fill="{WORK}" stroke="{SUB}"/><rect x="158" y="14" width="60" height="66" rx="10" fill="{TOOL}" opacity=".9"/>' + T(140,112,"研削逃げ溝",OK,12,"end"),
             ngc="研削する円筒面が段の隅までつながっていると、砥石の角の丸みで隅の近くが削れ残り、寸法が出ません。",
             okc="段の隅に、研削面より少し深い逃げ溝を設けます。砥石が隅の手前で止まっても、研削面全体を仕上げられます。"),
        dict(title="研削はここだけ、と指示する",
             ng=f'<path d="M20,130 V60 H70 V45 H170 V60 H230 V75 H280 V130 Z" fill="{WORK}" stroke="{SUB}"/><path d="M20,60 H70 V45 H170 V60 H230 V75 H280" fill="none" stroke="{NG}" stroke-width="4"/>' + T(150,26,"全面 Ra0.4 → 全部研削で高い",NG,12,"middle"),
             ok=f'<path d="M20,130 V60 H70 V45 H170 V60 H230 V75 H280 V130 Z" fill="{WORK}" stroke="{SUB}"/><line x1="20" y1="60" x2="70" y2="60" stroke="{OK}" stroke-width="5"/><line x1="170" y1="60" x2="230" y2="60" stroke="{OK}" stroke-width="5"/>' + T(150,26,"軸受がはまる2か所だけ研削",OK,12,"middle"),
             ngc="全体に厳しい粗さや公差を指示すると、すべての面が研削になり、加工時間とコストが大きく増えます。",
             okc="軸受・シールがはまる面だけを研削で指示し、ほかは旋削のまま（Ra 3.2など）にします。"),
    ],
    checks=[("研削する面","研削が必要な面だけを、粗さ・公差で指示します。"),("前加工と研削代","研削で削る量（研削代）を前工程に残しておきます。"),("熱処理との順番","焼入れ後に研削するのが基本です。"),("研削逃げ溝","段の隅には逃げ溝の形と寸法を描きます。"),("幾何公差","平面度・円筒度・振れなど、研削で守る項目を決めます。")],
    notes=[("φ20k6部はRa 0.4、研削仕上げとする。","はめあい部だけを研削"),("指示なき面の表面粗さはRa 3.2とする。","旋削のままでよい面"),("焼入れ後に研削とする。","焼入れのひずみを研削で取る"),("研削逃げ溝の寸法は図示による。","隅の形を加工者に伝える")],
    cost=dict(example="鋼の軸（φ20×100mm程度）の円筒研削",
              lot=[("1個（試作）",4,"段取り（芯出し・砥石の準備）を1個で負担する"),("10個",3,"段取りを分け合える"),("100個",2,"連続して研削できる"),("1,000個以上",1,"センタレス研削などで量産できる")],
              factors=[("基準：円筒面1か所",1,0,"段取り1回で済む"),("研削面が多い（全面研削）",1,2,"砥石の当て直しと時間が増える"),("焼入れ後の研削",1,1,"硬い材料で時間がかかる"),("数µmの形状公差",1,2,"仕上げに時間がかかり、検査も増える")],
              note="研削は前工程（旋削など）に追加する工程です。研削をやめられる面は旋削で終わらせるのが、いちばん大きなコスト削減になります。"),
))

# ============================================================ ワイヤ放電
cont = [(330,180),(300,180),(300,110),(420,110),(440,150),(500,150),(520,110),(560,110),(560,250),(460,250),(460,210),(400,210),(400,250),(300,250),(300,180)]
cd = "M" + " L".join(f"{x},{y}" for x, y in cont); CL = plen(cont)
wedm_contour = f"""{T(20,28,"上から見た図",SUB)}
<rect x="170" y="55" width="470" height="250" rx="3" fill="{WORK}"/>
<circle cx="330" cy="180" r="7" fill="{FIG}" stroke="{WORKS}"/>{T(336,206,"スタート穴",SUB,12)}
<path d="{cd}" fill="none" stroke="{DARK}" stroke-width="3" stroke-dasharray="{CL:.0f}" stroke-dashoffset="{CL:.0f}">{an("stroke-dashoffset",f"{CL:.0f};0;0","8s","0;.9;1")}</path>
<g><animateMotion dur="8s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;.9;1" calcMode="linear" path="{cd}"/>
  <circle r="12" fill="none" stroke="{CHIP}" stroke-width="2">{an("opacity","1;.15;1",".18s")}{an("r","9;14;9",".18s")}</circle>
  <circle r="5" fill="{TOOL}"/></g>
{T(170,326,"青い点＝ワイヤ（φ0.2mm程度）。スタート穴に通してから、輪郭をなぞって切り抜く",SUB,12)}"""
wedm_spark = f"""{T(20,28,"拡大図（上から）",SUB)}
<rect x="0" y="40" width="800" height="270" fill="#e0f2fe" opacity=".6"/>{T(30,300,"加工液（水）",SUB,12)}
<g>{mv("0 0;60 0;0 0","6s")}
  <rect x="430" y="70" width="400" height="210" fill="{WORK}"/>
  <circle cx="380" cy="175" r="34" fill="{TOOL}"/>{T(380,180,"−",'#fff',20,"middle",700)}
  {''.join(f'<polyline points="414,{y} 420,{y-6} 424,{y+4} 430,{y-2}" fill="none" stroke="{CHIP}" stroke-width="2.5">{an("opacity","0;1;0",f"{d}s",begin=f"-{b}s")}</polyline>' for y,d,b in [(150,.3,0),(175,.25,.1),(200,.35,.05),(162,.28,.2),(188,.32,.15)])}
  {''.join(f'<circle r="2.5" fill="{WORKS}"><animateMotion path="M{x},{y} q-30,{dy} -80,{dy*2}" dur="1.2s" begin="-{b}s" repeatCount="indefinite"/>{an("opacity","1;0","1.2s",begin=f"-{b}s")}</circle>' for x,y,dy,b in [(430,150,-20,0),(430,190,25,.4),(430,170,-8,.8)])}
</g>
{T(330,110,"ワイヤ（−）",TOOLD)}{T(560,110,"工作物（＋）",INK)}
{T(400,330,"すき間で火花放電が起き、表面を少しずつ溶かして飛ばす。刃物が触れないので、焼入れした硬い材料も切れる",SUB,12,"middle")}"""

PAGES.append(dict(
    slug="wire-edm", title="ワイヤ放電加工", sub="わいやほうでんかこう", en="WIRE EDM", cat="研削・特殊加工",
    desc="ワイヤ放電加工を動きで理解する。放電のしくみ、スタート穴、貫通形状、精度とコストの目安、設計のNG→OK例。",
    lead="細いワイヤと工作物の間に放電を起こし、糸のこのように輪郭を切り抜く加工です。<strong>刃物が触れないので、焼入れした硬い材料やピン角に近い内角も加工できます</strong>。ただし電気を通す材料で、貫通した形に限られます。",
    facts=[("使う機械","MACHINE","ワイヤ放電加工機"),("得意な形","GOOD AT","板状の輪郭・抜き型・パンチ"),("寸法公差","TOLERANCE","IT6〜7 程度（仕上げ切り）"),("表面粗さ","ROUGHNESS","Ra 0.4〜1.6 程度（仕上げ回数による）")],
    modes=[
        dict(id="contour",name="輪郭の切り抜き",svg=wedm_contour,
             text="あらかじめあけたスタート穴にワイヤを通し、プログラムどおりに輪郭をなぞって切り抜きます。ワイヤは常に送り出され、使い捨てです。",
             point="内側の窓形状にはスタート穴が必要です。精度が必要な面は、同じ輪郭を何回かなぞる「仕上げ切り」で精度と粗さを上げます。"),
        dict(id="spark",name="放電のしくみ",svg=wedm_spark,
             text="ワイヤと工作物を水の中でわずかに離し、電圧をかけて火花放電を起こします。熱で溶けた表面が少しずつ飛ばされて、切り進みます。",
             point="刃物の力がかからないので、薄くて弱い形や硬い材料も変形させずに切れます。一方で、電気を通さない樹脂やセラミックは加工できません。"),
    ],
    shapes=[
        ("good","複雑な輪郭（板）","プログラムどおりの輪郭を、そのまま切り抜けます。",f'<rect x="10" y="8" width="100" height="44" fill="{WORK}" stroke="{SUB}"/><polygon points="30,16 50,16 56,26 70,26 76,16 92,16 92,44 30,44" fill="{FIG}" stroke="{SUB}"/>'),
        ("good","焼入れ後の硬い材料","熱処理後に切れるので、ひずみの影響を受けません。",f'<rect x="20" y="14" width="80" height="32" fill="{WORK}" stroke="{SUB}"/>' + T(60,35,"HRC60",INK,12,"middle")),
        ("good","小さな内角R","ワイヤ半径程度（R0.1〜0.2）までの内角ができます。",f'<rect x="10" y="8" width="100" height="44" fill="{WORK}" stroke="{SUB}"/><polygon points="35,16 85,16 85,44 60,44 60,30 35,30" fill="{FIG}" stroke="{SUB}"/>'),
        ("good","抜き型・パンチ","パンチとダイを同じ輪郭から精度よく作れます。",f'<polygon points="12,12 52,12 52,48 12,48" fill="{WORK}" stroke="{SUB}"/><polygon points="22,20 42,20 42,40 22,40" fill="{FIG}" stroke="{SUB}"/><polygon points="72,20 92,20 92,40 72,40" fill="{WORK}" stroke="{SUB}"/>'),
        ("bad","止まり穴・ポケット","ワイヤが貫通するので、底のある形は作れません。→ 形彫り放電",f'<rect x="10" y="10" width="100" height="40" fill="{WORK}" stroke="{SUB}"/><rect x="40" y="10" width="40" height="22" fill="{FIG}" stroke="{NG}"/>'),
        ("bad","電気を通さない材料","樹脂・セラミック・ガラスは加工できません。",f'<rect x="20" y="14" width="80" height="32" fill="#e7e2d8" stroke="{SUB}"/>' + T(60,35,"樹脂",INK,12,"middle")),
    ],
    acc=dict(title="精度と表面粗さの目安",head=["加工方法","寸法公差の目安","Raの目安(μm)"],
             rows=[["1回切り","IT8 程度","1.6〜3.2"],["仕上げ切り（2〜4回）","IT6〜7 程度","0.4〜1.6"]],
             note="一般的な目安です。板厚・材料・機械で変わります。表面には放電による薄い変質層ができます。用途によっては仕上げ切りの回数を増やしたり、研磨で取り除いたりします。"),
    gdt=[("輪郭度・位置度","good","プログラムどおりに輪郭をなぞるので、形と位置の精度が出しやすい加工です。"),
         ("板厚方向の直角度","good","ワイヤは上下のガイドでまっすぐ張られるので、側面の直角が出ます（テーパ切りも可能）。"),
         ("上下面の平面度・平行度","so","ワイヤでは決まりません。前工程の研削などで仕上げておきます。")],
    ngok=[
        dict(title="底のある形はワイヤで切れない",
             ng=f'<rect x="40" y="30" width="220" height="90" fill="{WORK}" stroke="{SUB}"/><rect x="110" y="30" width="80" height="45" fill="{FIG}" stroke="{NG}" stroke-width="2"/>' + T(150,142,"止まりのポケットは切れない",NG,12,"middle") + T(20,20,"断面図",SUB,11),
             ok=f'<rect x="40" y="30" width="220" height="90" fill="{WORK}" stroke="{SUB}"/><rect x="110" y="30" width="80" height="90" fill="{FIG}" stroke="{OK}" stroke-width="2"/>' + T(150,142,"貫通する形にする",OK,12,"middle") + T(20,20,"断面図",SUB,11),
             ngc="ワイヤは工作物を貫通して張られるので、底のあるポケットや止まり穴の形は加工できません。",
             okc="貫通する形に変えるか、底が必要なら形彫り放電やフライスを使います。部品を分割して組み立てる方法もあります。"),
        dict(title="精度が要る部分だけワイヤで",
             ng=f'<path d="M30,20 H270 V130 H30 Z" fill="{WORK}" stroke="{NG}" stroke-width="3"/><rect x="120" y="50" width="60" height="50" fill="{FIG}" stroke="{NG}" stroke-width="3"/>' + T(150,145,"外形までワイヤで切る → 時間がかかる",NG,12,"middle"),
             ok=f'<path d="M30,20 H270 V130 H30 Z" fill="{WORK}" stroke="{SUB}" stroke-dasharray="6 4"/><rect x="120" y="50" width="60" height="50" fill="{FIG}" stroke="{OK}" stroke-width="3"/>' + T(150,145,"精度が要る窓だけワイヤ、外形は他の加工で",OK,12,"middle"),
             ngc="ワイヤ放電は切る速度が遅く、時間は「輪郭の長さ×板厚」でほぼ決まります。精度の要らない外形までワイヤで切ると高くなります。",
             okc="外形はレーザーやフライスで作り、精度が必要な輪郭だけをワイヤで切ります。"),
    ],
    checks=[("材料が電気を通すか","樹脂・セラミックは加工できません。"),("貫通する形か","底のある形はワイヤでは作れません。"),("内角Rの許容","ワイヤ半径ぶんのRが残ります。"),("スタート穴の位置","内側の形には、穴をあける位置が必要です。"),("仕上げ切りの回数","精度と粗さの要求から、加工先と決めます。")],
    notes=[("輪郭部はワイヤ放電加工とする。","精度が必要な輪郭を示す"),("指示なき内角部はR0.2以下とする。","ワイヤ半径ぶんのRを許容"),("スタート穴の位置は任意とする。","加工者に任せてよい場合"),("焼入れ後にワイヤ加工とする。","熱処理のひずみを受けない")],
    cost=dict(example="板厚20mmの鋼板から抜き型の窓を切る場合",
              lot=[("1個（試作）",3,"プログラム作成を1個で負担する"),("10個",2,"プログラムは使い回せる"),("100個",2,"1個あたりの加工時間はほぼ変わらない"),("1,000個以上",2,"量産向きではない（プレスなどが安い）")],
              factors=[("基準：1回切り",1,0,"いちばん速い切り方"),("仕上げ切り（2〜4回）",1,2,"同じ輪郭を何回もなぞる"),("板厚が厚い",1,1,"切る速度が遅くなる"),("輪郭が長い・数が多い",1,1,"時間は輪郭の長さにほぼ比例する")],
              note="1個あたりの加工時間が個数で減りにくい加工です。量産品は、ワイヤで型を作り、製品はプレスで打ち抜くのが一般的です。"),
))

# ============================================================ レーザー
lp = [(250,90),(550,90),(550,150),(470,150),(470,260),(330,260),(330,150),(250,150),(250,90)]
ld = "M" + " L".join(f"{x},{y}" for x, y in lp); LL = plen(lp)
laser_top = f"""{T(20,28,"上から見た図",SUB)}
<rect x="170" y="50" width="460" height="250" rx="3" fill="{WORK}"/>
<path d="{ld}" fill="none" stroke="{DARK}" stroke-width="3" stroke-dasharray="{LL:.0f}" stroke-dashoffset="{LL:.0f}">{an("stroke-dashoffset",f"{LL:.0f};0;0;0","6s","0;.7;.95;1")}</path>
{''.join(f'<circle cx="{x}" cy="{y}" r="13" fill="none" stroke="{DARK}" stroke-width="3" opacity="0">{an("opacity","0;0;1;1;0","6s",f"0;{t};{t+.01};.95;1")}</circle>' for x,y,t in [(290,120,.74),(510,120,.8),(400,215,.86)])}
<g><animateMotion dur="6s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;.7;1" calcMode="linear" path="{ld}"/>
  <circle r="16" fill="{HOT}" opacity=".35">{an("r","12;18;12",".25s")}</circle><circle r="7" fill="{TOOL}"/></g>
{T(170,326,"青い点＝ノズル（レーザーの焦点）。外形を一筆書きで切ったあと、穴を切る",SUB,12)}"""
laser_side = f"""{T(20,28,"断面図（切断の進む方向を横から）",SUB)}
<g>{mv("0 0;-240 0;0 0","6s")}<rect x="160" y="200" width="600" height="28" fill="{WORK}"/></g>
<polygon points="370,80 430,80 412,178 388,178" fill="{TOOL}"/><rect x="380" y="40" width="40" height="40" fill="{TOOLD}"/>
<line x1="400" y1="178" x2="400" y2="232" stroke="{HOT}" stroke-width="6">{an("opacity","1;.6;1",".15s")}</line>
{''.join(f'<line x1="400" y1="230" x2="{400+dx}" y2="{230+dy}" stroke="{HOT}" stroke-width="2.5" stroke-linecap="round">{an("opacity","1;0;1",f"{d}s",begin=f"-{b}s")}</line>' for dx,dy,d,b in [(-10,50,.2,0),(12,60,.25,.08),(-24,44,.22,.12),(28,48,.18,.05)])}
{A(440,130,410,170,"ink",1.5)}{T(448,128,"アシストガス",INK,13)}
{T(440,300,"溶けた金属をガスで下へ吹き飛ばす",SUB,13)}{T(170,190,"工作物（板）",INK)}"""

PAGES.append(dict(
    slug="laser", title="レーザー加工", sub="れーざーかこう", en="LASER CUTTING", cat="研削・特殊加工",
    desc="レーザー切断を動きで理解する。板厚と穴径の関係、細い部分の注意点、精度とコストの目安、設計のNG→OK例。",
    lead="細く絞ったレーザー光で板を溶かし、アシストガスで吹き飛ばして切る加工です。<strong>型がいらないので、1枚からでも複雑な外形をすぐ切れます</strong>。板金部品の展開形状の切り出しによく使います。",
    facts=[("使う機械","MACHINE","ファイバーレーザー加工機など"),("得意な形","GOOD AT","薄〜中板の外形・穴"),("寸法精度","ACCURACY","±0.1mm 程度（薄板）"),("切断面","SURFACE","すじ状の跡・わずかなテーパ")],
    modes=[
        dict(id="top",name="輪郭の切断",svg=laser_top,
             text="ノズルがプログラムどおりに動き、外形と穴を切っていきます。型が不要なので、図面のデータからすぐに加工できます。",
             point="切断幅（カーフ）は0.1〜0.3mm程度です。細かい溝やすき間は、この幅より広くないと切れません。"),
        dict(id="side",name="切断のしくみ",svg=laser_side,
             text="レーザーで板を局所的に溶かし、ノズルから吹き出すアシストガス（窒素・酸素など）で溶けた金属を下へ飛ばしながら切り進みます。",
             point="熱で切るので、切り口の近くは熱の影響を受けます。焼入れした部品や、熱で反りやすい薄くて長い形は注意が必要です。"),
    ],
    shapes=[
        ("good","薄板の複雑な外形","型なしで、どんな輪郭でも切れます。",f'<path d="M10,50 V20 L30,10 H70 L80,22 H110 V50 Z" fill="{WORK}" stroke="{SUB}"/>'),
        ("good","穴・切り欠き","板厚以上の直径なら、穴もきれいに切れます。",f'<rect x="10" y="10" width="100" height="40" fill="{WORK}" stroke="{SUB}"/><circle cx="35" cy="30" r="9" fill="{FIG}" stroke="{SUB}"/><rect x="62" y="20" width="30" height="20" rx="4" fill="{FIG}" stroke="{SUB}"/>'),
        ("good","板金の展開形状","曲げ前の平らな形を切り出します。",f'<path d="M30,8 H90 V22 H110 V38 H90 V52 H30 V38 H10 V22 H30 Z" fill="{WORK}" stroke="{SUB}"/><path d="M30,22 V38 M90,22 V38" stroke="{SUB}" stroke-dasharray="3 2"/>'),
        ("so","板厚より小さい穴","穴の形がくずれやすくなります。→ ドリルで追加工",f'<rect x="10" y="10" width="100" height="40" fill="{WORK}" stroke="{SUB}"/>' + "".join(f'<circle cx="{x}" cy="30" r="3" fill="{FIG}" stroke="{NG}"/>' for x in (35,60,85))),
        ("so","厚板","切断面のテーパ・粗さ・熱の影響が大きくなります。",f'<polygon points="20,10 100,10 104,50 16,50" fill="{WORK}" stroke="{SUB}"/>'),
        ("bad","はめあい穴（H7など）","切断のままでは精度が足りません。→ リーマで追加工",f'<rect x="10" y="10" width="100" height="40" fill="{WORK}" stroke="{SUB}"/><circle cx="60" cy="30" r="12" fill="{FIG}" stroke="{NG}"/>' + T(60,34,"H7",NG,11,"middle")),
    ],
    acc=dict(title="精度と切断面の目安",head=["板厚","寸法精度の目安","切断面"],num=False,
             rows=[["〜3mm（薄板）","±0.05〜0.1mm","きれい・テーパはほぼなし"],["3〜12mm（中板）","±0.1〜0.2mm","すじ状の跡が目立つ"],["12mm〜（厚板）","±0.2mm〜","テーパ・粗さ・熱影響が大きい"]],
             note="材料（鋼・ステンレス・アルミ）と機械の出力で変わる目安です。精度が必要な穴や面は、切断後に機械加工で仕上げます。"),
    gdt=[("輪郭・穴の位置","good","同じ板の中の形状どうしの位置は、プログラムで正確に決まります。"),
         ("切断面の直角度","so","厚い板ほど、切り口に小さなテーパがつきます。"),
         ("平面度（熱ひずみ）","so","切断の熱で薄くて長い部品は反ることがあります。")],
    ngok=[
        dict(title="穴は板厚以上の直径に",
             ng=f'<rect x="30" y="25" width="240" height="90" fill="{WORK}" stroke="{SUB}"/>' + "".join(f'<circle cx="{x}" cy="70" r="4" fill="{FIG}" stroke="{NG}" stroke-width="2"/>' for x in (80,130,180,230)) + T(150,142,"板厚6mmにφ3の穴",NG,12,"middle"),
             ok=f'<rect x="30" y="25" width="240" height="90" fill="{WORK}" stroke="{SUB}"/>' + "".join(f'<circle cx="{x}" cy="70" r="11" fill="{FIG}" stroke="{OK}" stroke-width="2"/>' for x in (80,130,180,230)) + T(150,142,"穴径を板厚以上に（小さい穴はドリル）",OK,12,"middle"),
             ngc="板厚より小さい穴は、熱がこもって形がくずれたり、ドロス（溶けた金属のかたまり）が残ったりします。",
             okc="レーザーで切る穴は、直径を板厚以上にするのが目安です。小さい穴が必要なら、下穴だけ切ってドリルで仕上げます。"),
        dict(title="細すぎる部分を作らない",
             ng=f'<path d="M30,120 V30 H50 V100 H60 V30 H80 V100 H90 V30 H110 V100 H120 V30 H140 V120 Z" fill="{WORK}" stroke="{NG}" stroke-width="2"/>' + T(160,80,"板厚より細い歯",NG,12) + T(160,96,"→ 熱で溶ける・反る",NG,12),
             ok=f'<path d="M30,120 V30 H60 V90 H80 V30 H110 V90 H130 V30 H160 V120 Z" fill="{WORK}" stroke="{OK}" stroke-width="2"/>' + T(180,80,"幅を板厚以上に",OK,12),
             ngc="板厚より細い部分や細長い突起は、切断の熱で溶けたり、反ったりします。",
             okc="細い部分の幅は板厚以上にし、熱がこもらない形にします。"),
    ],
    checks=[("板厚と材質","切断条件と精度がこれで決まります。"),("切断面のままでよいか","仕上げが必要な面を区別します。"),("穴径と板厚","小さい穴はドリルなど追加工にします。"),("ドロス・バリ","除去の要否を指示します。"),("熱の影響","焼入れ部品や熱に弱い部品は避けます。")],
    notes=[("外形・穴はレーザー切断とする。切断面の仕上げは不要。","切断面のままでよいことを伝える"),("ドロス・バリは除去のこと。","組立・安全のため"),("φ6H7は切断後リーマ仕上げとする。","精度穴は追加工")],
    cost=dict(example="板厚3mmの鋼板ブラケット（展開形状）",
              lot=[("1個（試作）",2,"型がいらないので、1個でも安い"),("10個",2,"1枚の板に並べて切れる"),("100個",1,"板取りを工夫して材料のムダを減らせる"),("1,000個以上",1,"量産ではプレスの抜き型が安くなることも")],
              factors=[("基準：単純な外形",1,0,"切断長さが短い"),("穴・切り欠きが多い",1,1,"切断長さと穴あけ回数が増える"),("厚板",1,1,"切る速度が遅くなる"),("精度穴の追加工",1,1,"リーマ・タップの工程が増える")],
              note="値段は「切断長さ」と「穴の数」でほぼ決まります。材料費は、1枚の板からどれだけ取れるか（板取り）で変わります。"),
))
