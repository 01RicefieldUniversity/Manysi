#!/usr/bin/env python3
"""A háttérkép (img/hatter.svg) előállítása, és beillesztése az index.html-be.

Futtatás a repó gyökeréből:  python3 tools/hatter.py
A rajz kézzel írt SVG; a hópelyheket és az ismétlődő díszeket ez a szkript sokszorozza.
"""
import math, random, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
random.seed(1956)

T = 90          # egy nappal→este út hossza másodpercben (oda-vissza váltakozik)
TALK = 14       # a beszélgetés köre másodpercben

def zigzag(x0, x1, y, amp, step):
    pts, x, up = [], x0, True
    while x <= x1 + 0.1:
        pts.append(f"{x:.0f},{y - amp if up else y + amp:.0f}")
        x += step; up = not up
    return " ".join(pts)

def diamonds(x0, x1, y, w, h, gap, fill):
    out, x = [], x0
    while x <= x1:
        out.append(f'<path d="M{x:.0f},{y-h} l{w},{h} l{-w},{h} l{-w},{-h}z" fill="{fill}"/>')
        x += gap
    return "".join(out)

# ------------------------------------------------------------------ stílus
def talk_frames(spans):
    """Szájmozgás: a megadott százalék-sávokban nyit-csuk."""
    fr = ["0%{opacity:0}"]
    for a, b in spans:
        p, on = a, True
        fr.append(f"{a - 0.1:.1f}%{{opacity:0}}")
        while p < b:
            fr.append(f"{p:.1f}%{{opacity:{1 if on else 0}}}")
            p += 1.6; on = not on
        fr.append(f"{b:.1f}%{{opacity:0}}")
    fr.append("100%{opacity:0}")
    return "".join(fr)

def bubble_frames(a, b):
    return (f"0%,{max(a - 1.5, 0):.1f}%{{opacity:0;transform:translateY(6px)}}"
            f"{a + 1.5:.1f}%,{b - 1.5:.1f}%{{opacity:1;transform:translateY(0)}}"
            f"{b + 1:.1f}%,100%{{opacity:0;transform:translateY(-4px)}}")

STYLE = f"""
.sc-d{{animation:sc-d {T}s ease-in-out infinite alternate}}
.sc-n{{animation:sc-n {T}s ease-in-out infinite alternate}}
.sc-sun{{animation:sc-sun {T}s ease-in-out infinite alternate}}
.sc-late{{animation:sc-late {T}s ease-in-out infinite alternate}}
.sc-tint{{animation:sc-tint {T}s ease-in-out infinite alternate}}
.sc-tint2{{animation:sc-tint2 {T}s ease-in-out infinite alternate}}
@keyframes sc-d{{0%,12%{{opacity:0}}52%{{opacity:1}}82%,100%{{opacity:.3}}}}
@keyframes sc-n{{0%,40%{{opacity:0}}84%,100%{{opacity:1}}}}
@keyframes sc-sun{{0%,8%{{transform:translateY(0)}}66%,100%{{transform:translateY(470px)}}}}
@keyframes sc-late{{0%,52%{{opacity:0}}86%,100%{{opacity:1}}}}
@keyframes sc-tint{{0%,30%{{opacity:0}}86%,100%{{opacity:.55}}}}
.sc-m1{{animation:sc-m1 {T}s ease-in-out infinite alternate}}.sc-m2{{animation:sc-m2 {T}s ease-in-out infinite alternate}}.sc-m3{{animation:sc-m3 {T}s ease-in-out infinite alternate}}
@keyframes sc-m1{{0%,30%{{fill:#b9cfe6}}86%,100%{{fill:#3c4f7b}}}}
@keyframes sc-m2{{0%,30%{{fill:#ffffff}}86%,100%{{fill:#8496bd}}}}
@keyframes sc-m3{{0%,30%{{fill:#d6e4f2}}86%,100%{{fill:#52648e}}}}
@keyframes sc-tint2{{0%,30%{{opacity:0}}86%,100%{{opacity:.3}}}}
.sc-tw{{animation:sc-tw 3.4s ease-in-out infinite alternate}}
@keyframes sc-tw{{from{{opacity:.25}}to{{opacity:1}}}}
.sc-f{{fill:#fff;animation:sc-f1 14s linear infinite}}
.sc-f.b{{animation-name:sc-f2}}.sc-f.c{{animation-name:sc-f3}}
@keyframes sc-f1{{from{{transform:translate(0,0)}}50%{{transform:translate(26px,780px)}}to{{transform:translate(-8px,1560px)}}}}
@keyframes sc-f2{{from{{transform:translate(0,0)}}35%{{transform:translate(-30px,546px)}}70%{{transform:translate(12px,1092px)}}to{{transform:translate(-16px,1560px)}}}}
@keyframes sc-f3{{from{{transform:translate(0,0)}}to{{transform:translate(44px,1560px)}}}}
.sc-bb1{{animation:sc-bb1 {TALK}s ease-in-out infinite}}.sc-bb2{{animation:sc-bb2 {TALK}s ease-in-out infinite}}
.sc-bb3{{animation:sc-bb3 {TALK}s ease-in-out infinite}}.sc-bb4{{animation:sc-bb4 {TALK}s ease-in-out infinite}}
@keyframes sc-bb1{{{bubble_frames(2, 24)}}}
@keyframes sc-bb2{{{bubble_frames(27, 49)}}}
@keyframes sc-bb3{{{bubble_frames(52, 74)}}}
@keyframes sc-bb4{{{bubble_frames(77, 98)}}}
.sc-tg{{animation:sc-tg {TALK}s linear infinite}}.sc-tb{{animation:sc-tb {TALK}s linear infinite}}
@keyframes sc-tg{{{talk_frames([(3, 14), (78, 88)])}}}
@keyframes sc-tb{{{talk_frames([(28, 38), (53, 64)])}}}
.sc-wave{{animation:sc-wave 2.6s ease-in-out infinite alternate}}
@keyframes sc-wave{{from{{transform:rotate(-7deg)}}to{{transform:rotate(9deg)}}}}
.sc-nod{{animation:sc-nod 4.2s ease-in-out infinite alternate}}
@keyframes sc-nod{{from{{transform:rotate(-2deg)}}to{{transform:rotate(2.5deg)}}}}
.sc-deer{{animation:sc-deer 6s ease-in-out infinite alternate}}
@keyframes sc-deer{{from{{transform:rotate(-3deg)}}to{{transform:rotate(3deg)}}}}
.sc-bird{{animation:sc-bird 5s ease-in-out infinite}}
@keyframes sc-bird{{0%,40%{{transform:rotate(0)}}48%,62%{{transform:rotate(-13deg)}}70%,100%{{transform:rotate(0)}}}}
.sc-smoke{{animation:sc-smoke 7s ease-out infinite}}
@keyframes sc-smoke{{from{{transform:translate(0,0) scale(.6);opacity:.55}}to{{transform:translate(26px,-90px) scale(1.7);opacity:0}}}}
.sc-blink{{animation:sc-blink 5.5s linear infinite}}
@keyframes sc-blink{{0%,95%,100%{{opacity:0}}96.5%,98.5%{{opacity:1}}}}
.sc-aur{{animation:sc-aur 11s ease-in-out infinite alternate}}
@keyframes sc-aur{{from{{transform:translateX(-30px) scaleY(.9)}}to{{transform:translateX(40px) scaleY(1.12)}}}}
.sc-txt{{font:700 21px/1 system-ui,-apple-system,"Segoe UI","Noto Sans",Roboto,Arial,sans-serif;fill:#14243b;text-anchor:middle}}
@media (prefers-reduced-motion:reduce){{#hatter *{{animation-play-state:paused!important}}.sc-bb1{{opacity:1!important;transform:none!important;animation:none}}}}
"""

DEFS = """
<linearGradient id="sc-g-day" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4c9fe3"/><stop offset=".55" stop-color="#a9d6f5"/><stop offset="1" stop-color="#e9f5fc"/></linearGradient>
<linearGradient id="sc-g-dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2d3273"/><stop offset=".45" stop-color="#a0508c"/><stop offset=".72" stop-color="#f08a5d"/><stop offset=".86" stop-color="#ffd08a"/><stop offset="1" stop-color="#ffe3b0"/></linearGradient>
<linearGradient id="sc-g-night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050d1f"/><stop offset=".6" stop-color="#0e2146"/><stop offset="1" stop-color="#27406e"/></linearGradient>
<linearGradient id="sc-g-aur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5dffb0" stop-opacity="0"/><stop offset=".45" stop-color="#5dffb0" stop-opacity=".42"/><stop offset="1" stop-color="#7ab8ff" stop-opacity="0"/></linearGradient>
<radialGradient id="sc-g-sun"><stop offset="0" stop-color="#fffbe0"/><stop offset=".55" stop-color="#ffe27a"/><stop offset="1" stop-color="#ffb347"/></radialGradient>
<radialGradient id="sc-g-glow"><stop offset="0" stop-color="#ffd27a" stop-opacity=".85"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>
<linearGradient id="sc-g-tint" gradientUnits="userSpaceOnUse" x1="0" y1="420" x2="0" y2="810"><stop offset="0" stop-color="#0b1f45" stop-opacity="0"/><stop offset=".3" stop-color="#0b1f45"/><stop offset="1" stop-color="#0b1f45"/></linearGradient>
<linearGradient id="sc-g-snow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dbe8f4"/></linearGradient>
<clipPath id="sc-c-coat"><path d="M-27,-172 C-40,-150 -52,-80 -56,-40 L56,-40 C52,-80 40,-150 27,-172 Z"/></clipPath>
<clipPath id="sc-c-szur"><path d="M-36,-184 C-66,-150 -72,-92 -64,-46 L64,-46 C72,-92 66,-150 36,-184 Z"/></clipPath>
"""

# ------------------------------------------------------------------ táj
def fir(x, y, h, snow=True, col="#1f4d3d"):
    w = h * 0.42
    out = [f'<rect x="{x-3:.0f}" y="{y-h*0.12:.0f}" width="6" height="{h*0.14:.0f}" fill="#4b3526"/>']
    for i, (fy, fw) in enumerate([(0.12, 1.0), (0.38, 0.78), (0.62, 0.54)]):
        top = y - h * (fy + 0.42); base = y - h * fy
        out.append(f'<path d="M{x:.0f},{top:.0f} L{x+w*fw:.0f},{base:.0f} L{x-w*fw:.0f},{base:.0f}Z" fill="{col}"/>')
        if snow:
            out.append(f'<path d="M{x:.0f},{top:.0f} L{x+w*fw*0.55:.0f},{top+(base-top)*0.55:.0f} Q{x:.0f},{top+(base-top)*0.4:.0f} {x-w*fw*0.55:.0f},{top+(base-top)*0.55:.0f}Z" fill="#f7fbff"/>')
    return "".join(out)

def landscape():
    o = []
    # Urál a jobb oldalon, lapos dombok balra
    o.append('<path d="M-640,560 L-640,486 C-420,470 -220,492 -40,500 C120,478 260,492 400,508 C470,498 520,470 600,452 L668,404 L716,446 L790,350 L846,416 L902,330 L962,408 L1034,366 L1112,438 L1180,410 L1240,450 L1322,388 L1404,442 L1492,368 L1572,448 L1664,400 L1760,454 L1840,430 L1840,560Z" fill="#b9cfe6" class="sc-m1"/>')
    o.append('<path d="M790,350 L812,382 L798,396 L776,388 L762,402 L756,388Z M902,330 L928,366 L910,380 L892,370 L876,384 L868,366Z M668,404 L684,422 L672,430 L656,424Z M1034,366 L1054,390 L1038,400 L1020,392Z M1322,388 L1342,412 L1326,420 L1308,410Z M1492,368 L1516,400 L1498,412 L1480,402 L1468,412 L1462,396Z M1664,400 L1682,420 L1668,428 L1652,420Z" fill="#fff" class="sc-m2"/>')
    o.append('<path d="M-640,560 L-640,520 C-420,502 -220,538 -40,528 C160,506 330,520 520,530 C700,512 860,496 1010,508 C1100,514 1180,506 1240,500 C1440,490 1640,514 1840,500 L1840,560Z" fill="#d6e4f2" class="sc-m3"/>')
    # tajga a jobb oldalon
    for x, y, h, c in [(742, 548, 70, "#2a5c4a"), (812, 552, 96, "#24523f"), (1000, 548, 84, "#2a5c4a"), (1068, 556, 120, "#1f4d3d"),
                       (1138, 550, 92, "#24523f"), (1196, 558, 130, "#1f4d3d"), (960, 560, 58, "#2a5c4a"),
                       (1284, 552, 98, "#2a5c4a"), (1352, 558, 74, "#24523f"), (1446, 552, 118, "#1f4d3d"), (1538, 558, 88, "#2a5c4a"),
                       (1628, 552, 128, "#1f4d3d"), (1716, 558, 82, "#24523f"), (1794, 554, 106, "#2a5c4a")]:
        o.append(fir(x, y, h, True, c))
    # sátor (csum) füsttel
    o.append('<g transform="translate(884 562)">'
             '<path d="M-6,-112 L4,-86 M10,-114 L0,-86 M2,-118 L2,-86" stroke="#4b3526" stroke-width="3" stroke-linecap="round"/>'
             '<path d="M2,-96 L50,0 L-46,0Z" fill="#b08a62"/><path d="M2,-96 L20,0 L-46,0Z" fill="#c49c72"/>'
             '<path d="M2,-96 L18,-62 Q2,-70 -14,-62Z" fill="#fff"/>'
             '<path d="M-4,0 L2,-40 L12,0Z" fill="#3a2a1f"/>'
             '<path d="M-4,0 L2,-40 L12,0Z" fill="#ffb84d" class="sc-late" opacity="0"/>'
             '<path d="M-40,-10 L44,-10 M-33,-24 L37,-24" stroke="#8a6a48" stroke-width="2" opacity=".7"/>'
             '</g>')
    for d in (0, 2.3, 4.6):
        o.append(f'<g transform="translate(886 446)"><circle r="9" fill="#eef3f8" class="sc-smoke" style="animation-delay:-{d}s"/></g>')
    # magyar oldal: nádtetős ház, gémeskút, kopasz fa
    def house(x, y=566, k=1):
        return (f'<g transform="translate({x} {y}) scale({k})">'
             '<rect x="-74" y="-48" width="148" height="48" fill="#fbf7ee"/>'
             '<rect x="-74" y="-10" width="148" height="10" fill="#d9cdb6"/>'
             '<path d="M-88,-46 L-58,-96 L58,-96 L88,-46Z" fill="#8b6b3e"/>'
             '<path d="M-88,-46 L-58,-96 L58,-96 L88,-46 L70,-52 Q40,-66 6,-58 Q-30,-68 -62,-54Z" fill="#fff"/>'
             '<rect x="26" y="-100" width="12" height="18" fill="#a86b4a"/><rect x="24" y="-104" width="16" height="5" fill="#fff"/>'
             '<rect x="-50" y="-36" width="22" height="20" fill="#5b7fa6"/><rect x="-50" y="-36" width="22" height="20" fill="#ffc94d" class="sc-late" opacity="0"/>'
             '<path d="M-39,-36 v20 M-50,-26 h22" stroke="#3d2b1f" stroke-width="2"/>'
             '<rect x="-54" y="-40" width="30" height="4" fill="#3d7a4a"/>'
             '<rect x="14" y="-36" width="22" height="20" fill="#5b7fa6"/><rect x="14" y="-36" width="22" height="20" fill="#ffc94d" class="sc-late" opacity="0"/>'
             '<path d="M25,-36 v20 M14,-26 h22" stroke="#3d2b1f" stroke-width="2"/>'
             '<rect x="10" y="-40" width="30" height="4" fill="#3d7a4a"/>'
             '<rect x="-12" y="-38" width="16" height="38" fill="#6b4a2f"/>'
             '</g>')
    o.append(house(236)); o.append(house(-250, 560, .8))
    o.append('<g transform="translate(84 566)" stroke="#4b3526" stroke-linecap="round" fill="none">'
             '<path d="M0,0 V-78" stroke-width="6"/><path d="M-58,-52 L44,-104" stroke-width="5"/><path d="M44,-104 V-34" stroke-width="2.5"/>'
             '<rect x="34" y="-34" width="20" height="16" fill="#6b4a2f" stroke="none"/>'
             '<rect x="26" y="-16" width="36" height="16" fill="#9a8672" stroke="none"/><rect x="24" y="-20" width="40" height="5" fill="#fff" stroke="none"/>'
             '</g>')
    def tree(x, k=1):
        return (f'<g transform="translate({x} 566) scale({k})" stroke="#5a4233" stroke-linecap="round" fill="none">'
             '<path d="M0,0 C-2,-30 2,-50 0,-74" stroke-width="7"/>'
             '<path d="M0,-50 C-16,-66 -26,-80 -30,-104 M0,-60 C14,-76 24,-88 30,-112 M0,-74 C-4,-92 -2,-108 4,-126 M-20,-78 C-32,-82 -40,-90 -46,-100 M20,-86 C32,-88 40,-94 48,-104" stroke-width="3.5"/>'
             '<path d="M-30,-104 l-6,-4 M30,-112 l8,-2 M4,-126 l-4,-6" stroke="#fff" stroke-width="4"/>'
             '</g>')
    for x, k in [(26, 1), (-96, .8), (-410, 1.1), (-540, .85)]:
        o.append(tree(x, k))
    return "".join(o)

def ground():
    return ('<path d="M-640,810 L-640,570 C-420,552 -220,580 -40,566 C120,548 300,560 470,572 C600,580 760,556 920,560 C1040,562 1150,574 1240,566 C1440,550 1640,578 1840,566 L1840,810Z" fill="url(#sc-g-snow)"/>'
            '<path d="M-640,810 L-640,676 C-420,660 -220,692 -40,680 C140,650 330,664 520,676 C720,690 900,650 1240,672 C1440,690 1640,658 1840,676 L1840,810Z" fill="#fff"/>'
            '<path d="M120,612 q60,-14 120,0 M840,606 q70,-12 150,2 M560,628 q50,-10 96,0" stroke="#c7d9ea" stroke-width="3" fill="none" stroke-linecap="round"/>')

# ------------------------------------------------------------------ figurák
SKIN_B, SKIN_G = "#f2c7a2", "#efc29b"

def face(look, talk_cls, skin):
    """look: +1 jobbra néz, -1 balra. Az origó a fej közepe."""
    d = 2.2 * look
    return (f'<ellipse cx="{-9+d}" cy="-1" rx="3" ry="3.6" fill="#2a1d16"/><ellipse cx="{9+d}" cy="-1" rx="3" ry="3.6" fill="#2a1d16"/>'
            f'<circle cx="{-8+d+look*.6}" cy="-2.2" r="1" fill="#fff"/><circle cx="{10+d+look*.6}" cy="-2.2" r="1" fill="#fff"/>'
            f'<g class="sc-blink" opacity="0"><rect x="{-14+d}" y="-6" width="10" height="9" fill="{skin}"/><rect x="{4+d}" y="-6" width="10" height="9" fill="{skin}"/>'
            f'<path d="M{-12+d},0 h6 M{6+d},0 h6" stroke="#2a1d16" stroke-width="1.6" stroke-linecap="round"/></g>'
            f'<path d="M{-13+d},-8 q4,-3 8,-1 M{5+d},-9 q4,-2 8,1" stroke="#4a3020" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
            f'<circle cx="-15" cy="8" r="5.5" fill="#f08a80" opacity=".5"/><circle cx="15" cy="8" r="5.5" fill="#f08a80" opacity=".5"/>'
            f'<path d="M{-8+look},9 Q{look},18 {8+look},9" stroke="#8a3d30" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
            f'<path d="M{-7+look},10 Q{look},22 {7+look},10Z" fill="#8a2f2a" class="{talk_cls}" opacity="0"/>')

def falcon():
    """Kerecsensólyom; origó a lába, jobbra néz."""
    return ('<g class="sc-bird">'
            '<path d="M-8,-12 L-26,24 L-14,22 L-10,30 L-2,6Z" fill="#5f432b"/>'
            '<path d="M-14,-44 C-24,-30 -22,-10 -6,0 L8,0 C18,-12 16,-34 6,-46Z" fill="#7b5a3a"/>'
            '<path d="M-2,-44 C-8,-30 -6,-12 2,-2 L8,0 C17,-12 15,-34 6,-46Z" fill="#f3e6cb"/>'
            '<path d="M3,-30 l2,5 M8,-24 l1,5 M2,-18 l2,5 M9,-14 l1,4 M5,-9 l1,4" stroke="#6a4a2e" stroke-width="1.8" stroke-linecap="round"/>'
            '<path d="M-14,-40 C-22,-28 -22,-12 -12,-2 C-10,-16 -10,-30 -6,-42Z" fill="#5f432b"/>'
            '<g transform="translate(-2 -52)"><g class="sc-nod">'
            '<circle r="12" fill="#e9d9b8"/><path d="M-12,-2 C-10,-12 6,-14 11,-5 C4,-9 -6,-8 -12,-2Z" fill="#7b5a3a"/>'
            '<path d="M4,0 q3,7 0,11 q-4,-4 -4,-10Z" fill="#4a3322"/>'
            '<circle cx="4" cy="-2" r="3.4" fill="#f2c230"/><circle cx="4.4" cy="-2" r="2.2" fill="#17110c"/><circle cx="5.1" cy="-2.8" r=".7" fill="#fff"/>'
            '<path d="M10,-1 q9,1 7,9 q-3,-4 -8,-3Z" fill="#59636f"/><path d="M9,-3 q4,-1 6,2 l-6,2Z" fill="#f2c230"/>'
            '</g></g>'
            '<path d="M-4,0 v7 M4,0 v7 M-8,7 h8 M0,7 h8" stroke="#f2c230" stroke-width="3" stroke-linecap="round"/>'
            '</g>')

def boy():
    o = ['<g>']
    # cifraszűr a vállon
    o.append('<path d="M-36,-184 C-66,-150 -72,-92 -64,-46 L64,-46 C72,-92 66,-150 36,-184 Z" fill="#eadcba" stroke="#c9b68a" stroke-width="2"/>')
    o.append('<g clip-path="url(#sc-c-szur)">'
             '<rect x="-80" y="-62" width="160" height="18" fill="#b3122b"/>'
             f'<polyline points="{zigzag(-74, 74, -53, 4, 8)}" fill="none" stroke="#eadcba" stroke-width="2"/>'
             '<rect x="-80" y="-68" width="160" height="4" fill="#2f6b3f"/>'
             '<path d="M-70,-150 C-62,-110 -64,-80 -62,-60 M70,-150 C62,-110 64,-80 62,-60" stroke="#b3122b" stroke-width="7" fill="none"/>'
             '</g>')
    for x in (-52, -30, 30, 52):
        o.append(f'<g transform="translate({x} -84)"><circle r="5" fill="#b3122b"/><circle r="2" fill="#f6c844"/><path d="M0,5 v9 M0,10 q-6,-2 -7,-7 M0,10 q6,-2 7,-7" stroke="#2f6b3f" stroke-width="2" fill="none" stroke-linecap="round"/></g>')
    # csizma, nadrág
    o.append('<path d="M-24,-44 h20 v32 h12 q8,0 8,8 v4 h-40Z" fill="#15161c"/><path d="M4,-44 h20 v32 h12 q8,0 8,8 v4 h-40Z" fill="#1d1f27"/>')
    o.append('<path d="M-24,-44 h20 v6 h-20Z M4,-44 h20 v6 h-20Z" fill="#3a3d49"/>')
    o.append('<path d="M-26,-112 h52 l-2,70 h-20 l-4,-48 l-4,48 h-20Z" fill="#23252e"/>')
    # ing, mellény
    o.append('<path d="M-30,-182 q30,-10 60,0 l2,76 h-64Z" fill="#fff"/>')
    o.append('<path d="M-30,-182 L-9,-186 L0,-150 L9,-186 L30,-182 L32,-108 L4,-108 L0,-116 L-4,-108 L-32,-108Z" fill="#1d1f27"/>')
    o.append('<path d="M-11,-180 L-3,-150 L-5,-112 M11,-180 L3,-150 L5,-112" stroke="#c81e3a" stroke-width="3" fill="none"/>')
    for y in (-170, -156, -142, -128):
        o.append(f'<circle cx="-13" cy="{y}" r="2.2" fill="#dfe4ee"/><circle cx="13" cy="{y}" r="2.2" fill="#dfe4ee"/>')
    for sx in (-1, 1):
        o.append(f'<g transform="translate({22*sx} -126)"><circle r="4" fill="#c81e3a"/><circle r="1.6" fill="#f6c844"/><path d="M0,4 q-5,5 -2,10 M0,4 q5,5 2,10" stroke="#3d8b52" stroke-width="2" fill="none"/></g>')
    o.append('<rect x="-32" y="-114" width="64" height="8" fill="#7a1420"/>')
    # jobb kar: nyitott tenyérrel a lány felé
    o.append('<g transform="translate(28 -176)"><g class="sc-nod">'
             '<path d="M-4,-2 C16,-4 34,6 46,22 C50,30 44,38 36,36 C24,34 6,24 -6,18Z" fill="#fff" stroke="#c3ccd8" stroke-width="1.6"/>'
             '<path d="M34,20 l12,6 l-6,12 l-12,-6Z" fill="#c81e3a"/>'
             f'<circle cx="50" cy="34" r="8" fill="{SKIN_B}"/><path d="M52,27 l8,-5 M56,31 l9,-2 M56,36 l9,2" stroke="{SKIN_B}" stroke-width="4" stroke-linecap="round"/>'
             '</g></g>')
    # bal kar a sólyommal
    o.append('<path d="M-27,-170 L-56,-140 L-90,-160" stroke="#c3ccd8" stroke-width="25" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append('<path d="M-27,-170 L-56,-140 L-90,-160" stroke="#fff" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append('<path d="M-84,-157 L-108,-166" stroke="#7a4a24" stroke-width="20" stroke-linecap="round"/><path d="M-82,-168 l6,20" stroke="#5a3418" stroke-width="3" stroke-linecap="round"/>')
    o.append('<path d="M-100,-160 q-2,14 6,22" stroke="#5a3418" stroke-width="2" fill="none" stroke-linecap="round"/>')
    o.append(f'<g transform="translate(-104 -177)">{falcon()}</g>')
    # fej
    o.append(f'<rect x="-8" y="-196" width="16" height="16" fill="{SKIN_B}"/>')
    o.append('<path d="M-10,-186 L0,-176 L10,-186 L12,-180 L0,-170 L-12,-180Z" fill="#fff"/>')
    o.append('<g transform="translate(0 -214)">'
             '<path d="M-26,-6 C-28,-26 28,-26 26,-6 L26,6 L-26,6Z" fill="#4a2f1c"/>'
             f'<circle r="25" fill="{SKIN_B}"/><circle cx="-25" cy="2" r="5" fill="{SKIN_B}"/><circle cx="25" cy="2" r="5" fill="{SKIN_B}"/>'
             '<path d="M-25,-4 C-22,-24 22,-24 25,-4 C14,-14 -10,-16 -25,-4Z" fill="#4a2f1c"/>'
             + face(1, "sc-tb", SKIN_B) +
             # kalap árvalányhajjal
             '<path d="M-22,-16 C-22,-46 22,-46 22,-16Z" fill="#15161c"/>'
             '<ellipse cy="-15" rx="40" ry="7.5" fill="#1d1f27"/>'
             '<path d="M-22,-23 C-10,-19 10,-19 22,-23 L22,-17 C10,-13 -10,-13 -22,-17Z" fill="#c81e3a"/>'
             '<path d="M-22,-20.4 C-10,-16.4 10,-16.4 22,-20.4" stroke="#fff" stroke-width="1.4" fill="none"/>'
             '<path d="M-18,-22 C-30,-34 -44,-36 -58,-30 M-18,-24 C-28,-40 -42,-46 -56,-44 M-17,-26 C-24,-44 -36,-54 -50,-56 M-16,-27 C-20,-44 -28,-56 -40,-62" stroke="#fffdf4" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
             '</g>')
    o.append('</g>')
    return "".join(o)

def deer():
    """Rénszarvas; origó az első lábak alja, balra néz."""
    return ('<g>'
            '<path d="M22,-70 L18,0 h9 l5,-66Z M104,-74 L112,0 h9 l-4,-72Z" fill="#5d4a3a"/>'
            '<path d="M6,-70 L2,0 h10 l6,-66Z M88,-74 L96,0 h10 l-4,-72Z" fill="#74604c"/>'
            '<path d="M2,-6 h10 v6 h-10Z M18,-6 h9 v6 h-9Z M96,-6 h10 v6 h-10Z M112,-6 h9 v6 h-9Z" fill="#2a2018"/>'
            '<path d="M-2,-112 C8,-140 60,-142 100,-134 C126,-128 132,-100 122,-82 C112,-66 80,-62 50,-64 C20,-66 -4,-76 -2,-112Z" fill="#8b7560"/>'
            '<path d="M20,-70 C50,-58 88,-60 112,-74 C104,-66 76,-62 50,-64 C36,-65 26,-67 20,-70Z" fill="#e8dfd0"/>'
            '<path d="M124,-118 q12,2 10,14 q-8,0 -12,-6Z" fill="#f3ede2"/>'
            # nyak sörénnyel, díszes nyakörv
            '<path d="M-2,-112 C-10,-134 -18,-150 -22,-170 L8,-178 C14,-160 26,-146 40,-132 C30,-112 12,-100 -2,-112Z" fill="#8b7560"/>'
            '<path d="M-14,-146 C-12,-124 -4,-104 10,-92 C16,-100 20,-112 22,-124 C8,-130 -4,-138 -14,-146Z" fill="#efe7da"/>'
            '<path d="M-10,-150 L26,-136 L22,-126 L-14,-140Z" fill="#c81e3a"/>'
            + "".join(f'<circle cx="{-6+i*8}" cy="{-143+i*3.4}" r="1.8" fill="#f6c844"/>' for i in range(4)) +
            '<path d="M6,-132 v16 M3,-116 h6" stroke="#c81e3a" stroke-width="3" stroke-linecap="round"/><circle cx="6" cy="-112" r="4" fill="#f6c844"/>'
            # fej, agancs
            '<g transform="translate(-6 -174)"><g class="sc-deer">'
            '<path d="M2,-16 C-6,-40 -4,-60 6,-78 M-2,-44 C-14,-50 -22,-60 -26,-74 M2,-62 C-8,-70 -12,-82 -10,-94 M6,-78 C4,-90 8,-100 16,-108 M6,-78 C14,-84 24,-86 34,-84" stroke="#cdbb9c" stroke-width="5" fill="none" stroke-linecap="round"/>'
            '<path d="M14,-14 C12,-38 20,-56 34,-70 M16,-40 C26,-42 36,-48 42,-58 M34,-70 C34,-82 40,-92 50,-98 M34,-70 C44,-72 54,-70 62,-64" stroke="#b8a584" stroke-width="5" fill="none" stroke-linecap="round"/>'
            '<path d="M20,-14 q16,-8 20,4 q-10,6 -20,2Z" fill="#74604c"/>'
            '<path d="M24,-8 C22,-22 -2,-26 -18,-16 C-34,-6 -50,6 -54,16 C-56,24 -46,28 -36,24 C-20,18 8,16 22,6Z" fill="#8b7560"/>'
            '<path d="M-54,16 C-56,24 -46,28 -36,24 C-34,18 -40,12 -48,10Z" fill="#efe7da"/>'
            '<ellipse cx="-52" cy="16" rx="5" ry="4" fill="#2a2018"/>'
            '<circle cx="-4" cy="-6" r="3.6" fill="#1c140e"/><circle cx="-5" cy="-7" r="1.1" fill="#fff"/>'
            '<path d="M-40,22 q6,3 12,-1" stroke="#4a3a2c" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
            '</g></g>'
            '</g>')

def girl():
    o = ['<g>']
    # kendő hátul, rojtokkal
    o.append('<path d="M-28,-204 C-44,-190 -50,-160 -46,-132 L46,-132 C50,-160 44,-190 28,-204Z" fill="#c2182f"/>')
    o.append("".join(f'<path d="M{x},-133 v10" stroke="#c2182f" stroke-width="2.2" stroke-linecap="round"/>' for x in range(-44, 46, 6)))
    # szőrmecsizma
    o.append('<path d="M6,-46 h22 v46 h-36 v-4 q0,-8 14,-8Z" fill="#a87a50"/><path d="M-22,-46 h22 v46 h-36 v-4 q0,-8 14,-8Z" fill="#b98a5e"/>')
    o.append('<path d="M-22,-34 h22 v6 h-22Z M6,-34 h22 v6 h-22Z" fill="#c2182f"/><path d="M-22,-26 h22 v3 h-22Z M6,-26 h22 v3 h-22Z" fill="#1f3f73"/>')
    # kabát (szahi) díszítősávokkal
    o.append('<path d="M-27,-172 C-40,-150 -52,-80 -56,-40 L56,-40 C52,-80 40,-150 27,-172 Z" fill="#1f5b96"/>')
    o.append('<g clip-path="url(#sc-c-coat)">'
             '<rect x="-60" y="-74" width="120" height="22" fill="#f6efe0"/>'
             + diamonds(-54, 56, -63, 6, 7, 15, "#c2182f") +
             '<rect x="-60" y="-78" width="120" height="4" fill="#f2b632"/><rect x="-60" y="-54" width="120" height="4" fill="#f2b632"/>'
             '<rect x="-60" y="-52" width="120" height="14" fill="#6b4a33"/>'
             + "".join(f'<circle cx="{x}" cy="-52" r="5" fill="#6b4a33"/>' for x in range(-56, 60, 9)) +
             '<rect x="-8" y="-176" width="16" height="102" fill="#f6efe0"/>'
             + "".join(f'<path d="M0,{y-6} l5,6 l-5,6 l-5,-6Z" fill="#c2182f"/>' for y in range(-160, -80, 16)) +
             '<path d="M-8,-176 v102 M8,-176 v102" stroke="#f2b632" stroke-width="2.5"/>'
             '</g>')
    # jobb kar a szarvas nyakán
    o.append('<path d="M22,-170 C44,-168 62,-150 70,-134 C74,-126 66,-118 58,-122 C46,-128 28,-140 16,-148Z" fill="#1f5b96"/>')
    o.append('<path d="M56,-140 l14,8 l-6,12 l-14,-8Z" fill="#f6efe0"/><path d="M59,-135 l8,5" stroke="#c2182f" stroke-width="3"/>')
    o.append('<path d="M62,-130 q14,-2 16,8 q0,8 -10,8 q-10,-2 -12,-8Z" fill="#8a3b2a"/>')
    # bal kar: integet
    o.append('<g transform="translate(-24 -166)"><g class="sc-wave">'
             '<path d="M4,-4 C-14,-10 -30,-22 -40,-38 C-44,-46 -36,-54 -28,-50 C-16,-42 0,-28 10,-14Z" fill="#1f5b96"/>'
             '<path d="M-42,-36 l14,-10 l8,10 l-14,10Z" fill="#f6efe0"/><path d="M-36,-34 l9,-6" stroke="#c2182f" stroke-width="3"/>'
             '<path d="M-44,-44 q-10,-10 -4,-20 q8,-8 16,0 q4,8 -2,16Z" fill="#8a3b2a"/><path d="M-36,-58 q8,-8 12,2" stroke="#8a3b2a" stroke-width="6" fill="none" stroke-linecap="round"/>'
             '</g></g>')
    # gyöngygallér
    o.append('<path d="M-22,-174 C-16,-152 16,-152 22,-174 L14,-178 C8,-166 -8,-166 -14,-178Z" fill="#f6efe0"/>')
    o.append("".join(f'<circle cx="{18*math.sin(a):.1f}" cy="{-176+15*math.cos(a):.1f}" r="2.4" fill="{c}"/>'
                     for a, c in zip([-1.0, -0.6, -0.2, 0.2, 0.6, 1.0], ["#c2182f", "#f2b632", "#1f3f73", "#c2182f", "#f2b632", "#1f3f73"])))
    # fej
    o.append('<path d="M-24,-212 C-36,-200 -40,-178 -38,-158 L-16,-170 C-22,-184 -22,-198 -18,-210Z M24,-212 C36,-200 40,-178 38,-158 L16,-170 C22,-184 22,-198 18,-210Z" fill="#c2182f"/>')
    o.append("".join(f'<path d="M{sx*(18+i*5)},{-168+i*3} l{sx*1},9" stroke="#c2182f" stroke-width="2" stroke-linecap="round"/>' for sx in (-1, 1) for i in range(5)))
    o.append(f'<rect x="-7" y="-184" width="14" height="12" fill="{SKIN_G}"/>')
    o.append('<g transform="translate(0 -200)">'
             f'<circle r="24" fill="{SKIN_G}"/>'
             '<path d="M-24,-2 C-24,-26 24,-26 24,-2 C16,-14 6,-18 0,-18 C-6,-18 -16,-14 -24,-2Z" fill="#1b1410"/>'
             '<path d="M0,-18 v-6" stroke="#3a2a20" stroke-width="1.2"/>'
             + face(-1, "sc-tg", SKIN_G) +
             # kendő elöl
             '<path d="M-26,-4 C-30,-34 30,-34 26,-4 C20,-20 8,-25 0,-25 C-8,-25 -20,-20 -26,-4Z" fill="#c2182f"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="2.1" fill="#f2b632"/><circle cx="{x}" cy="{y}" r=".9" fill="#2f6b3f"/>' for x, y in [(-19, -17), (-10, -24), (0, -27), (10, -24), (19, -17)]) +
             '</g>')
    # két copf piros szalaggal
    for sx in (-1, 1):
        o.append(f'<path d="M{20*sx},-196 C{30*sx},-176 {24*sx},-150 {20*sx},-118" stroke="#1b1410" stroke-width="8" fill="none" stroke-linecap="round"/>'
                 f'<path d="M{15*sx},-124 h{10*sx}" stroke="#c2182f" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M{20*sx},-118 v10" stroke="#1b1410" stroke-width="6" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)

def bubble(x, y, w, text, cls, tail_x):
    return (f'<g transform="translate({x} {y})"><g class="{cls}" opacity="0">'
            f'<rect x="{-w/2}" y="-40" width="{w}" height="40" rx="14" fill="#fff" stroke="#14243b" stroke-width="2"/>'
            f'<path d="M{tail_x-8},-1 L{tail_x},14 L{tail_x+8},-1Z" fill="#fff" stroke="#14243b" stroke-width="2" stroke-linejoin="round"/>'
            f'<rect x="{tail_x-9}" y="-4" width="18" height="5" fill="#fff"/>'
            f'<text class="sc-txt" y="-13">{text}</text></g></g>')

def flakes(n, front):
    o = []
    for _ in range(n):
        x = random.uniform(-640, 1840) if random.random() < 0.55 else random.uniform(280, 920)
        r = random.choice([1.6, 1.9, 2.2, 2.6, 3.2] if front else [1.2, 1.5, 1.8, 2.2])
        dur = random.uniform(13, 24) if front else random.uniform(19, 32)
        cls = random.choice(["", " b", " c"])
        o.append(f'<circle class="sc-f{cls}" cx="{x:.0f}" cy="-730" r="{r}" opacity="{random.choice([.65, .8, .95])}" '
                 f'style="animation-duration:{dur:.1f}s;animation-delay:-{random.uniform(0, dur):.1f}s"/>')
    return "".join(o)

def stars(n):
    o = []
    for _ in range(n):
        x, y = random.uniform(-640, 1840), random.uniform(-710, 430)
        o.append(f'<circle class="sc-tw" cx="{x:.0f}" cy="{y:.0f}" r="{random.choice([1, 1.3, 1.6, 2])}" fill="#fff" style="animation-delay:-{random.uniform(0, 3.4):.1f}s"/>')
    return "".join(o)

def scene():
    BX, GX, FY = 457, 627, 738      # a fiú és a lány helye, talpszint
    p = []
    p.append(f'<svg id="hatter" xmlns="http://www.w3.org/2000/svg" viewBox="0 -340 1200 1140" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">')
    p.append(f"<style>{STYLE}</style><defs>{DEFS}</defs>")
    p.append('<rect x="-640" y="-720" width="2480" height="1530" fill="url(#sc-g-day)"/>')
    p.append('<rect x="-640" y="-720" width="2480" height="1530" fill="url(#sc-g-dusk)" class="sc-d" opacity="0"/>')
    p.append('<rect x="-640" y="-720" width="2480" height="1530" fill="url(#sc-g-night)" class="sc-n" opacity="0"/>')
    p.append(f'<g class="sc-late" opacity="0">{stars(170)}'
             '<g transform="translate(600 120) scale(1.7 1)"><path class="sc-aur" d="M-760,60 C-560,-70 -380,70 -200,-10 C-60,-80 80,50 240,-30 C400,-100 560,20 760,-40 L760,130 C560,60 420,200 240,120 C80,50 -80,210 -260,130 C-420,60 -560,190 -760,200Z" fill="url(#sc-g-aur)" opacity=".8"/></g>'
             '<g transform="translate(782 176)"><circle r="60" fill="url(#sc-g-glow)" opacity=".35"/><path d="M8,-34 A36,36 0 1 0 34,10 A29,29 0 1 1 8,-34Z" fill="#fff6d6"/></g></g>')
    p.append('<g transform="translate(404 130)"><g class="sc-sun"><circle r="92" fill="url(#sc-g-glow)" opacity=".5"/><circle r="44" fill="url(#sc-g-sun)"/></g></g>')
    p.append(landscape())
    p.append(ground())
    p.append('<rect x="-640" y="420" width="2480" height="390" fill="url(#sc-g-tint)" class="sc-tint" opacity="0"/>')
    # meleg fények este
    p.append('<g class="sc-late" opacity="0"><circle cx="-270" cy="540" r="38" fill="url(#sc-g-glow)"/><circle cx="-220" cy="540" r="38" fill="url(#sc-g-glow)"/><circle cx="197" cy="540" r="46" fill="url(#sc-g-glow)"/><circle cx="261" cy="540" r="46" fill="url(#sc-g-glow)"/><circle cx="888" cy="548" r="50" fill="url(#sc-g-glow)"/></g>')
    p.append(flakes(66, False))
    # árnyékok, figurák
    p.append(f'<ellipse cx="{BX-10}" cy="{FY+2}" rx="76" ry="9" fill="#b9cde2" opacity=".7"/><ellipse cx="{GX+96}" cy="{FY+2}" rx="156" ry="10" fill="#b9cde2" opacity=".7"/>')
    p.append(f'<g transform="translate({GX+112} {FY})">{deer()}</g>')
    p.append(f'<g transform="translate({GX} {FY})">{girl()}</g>')
    p.append(f'<g transform="translate({BX} {FY})">{boy()}</g>')
    p.append('<rect x="-640" y="-720" width="2480" height="1530" fill="#0b1f45" class="sc-tint2" opacity="0"/>')
    p.append(flakes(48, True))
    # beszédbuborékok
    p.append(bubble(GX + 4, 474, 150, "Паща о̄лэн!", "sc-bb1", -4))
    p.append(bubble(BX + 6, 442, 86, "Szia!", "sc-bb2", 0))
    p.append(bubble(BX + 6, 442, 150, "Паща о̄лэн!", "sc-bb3", 0))
    p.append(bubble(GX + 4, 474, 86, "Szia!", "sc-bb4", -4))
    p.append("</svg>")
    return "".join(p)

if __name__ == "__main__":
    svg = scene()
    (ROOT / "img" / "hatter.svg").write_text('<?xml version="1.0" encoding="UTF-8"?>\n' + svg + "\n", encoding="utf-8")
    idx = ROOT / "index.html"
    if idx.exists():
        html = idx.read_text(encoding="utf-8")
        new, n = re.subn(r"(<!-- HATTER:START -->).*?(<!-- HATTER:END -->)", lambda m: m.group(1) + "\n" + svg + "\n" + m.group(2), html, flags=re.S)
        if n:
            idx.write_text(new, encoding="utf-8")
    print("hatter.svg:", len(svg), "bájt")
