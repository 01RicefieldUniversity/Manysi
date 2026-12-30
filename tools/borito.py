#!/usr/bin/env python3
"""Megosztási borító az animált háttérből: img/borito.png (fekvő) és img/borito-allo.png (álló).
Futtatás a repó gyökeréből: python3 tools/borito.py   (kell hozzá: playwright és Chrome)"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
SVG = (ROOT / "img" / "hatter.svg").read_text(encoding="utf-8").split("?>", 1)[1]
T = 37000   # alkonyat, ms
def page(vb, top, size, sub):
    return f"""<!doctype html><meta charset=utf-8><style>*{{margin:0}}body{{overflow:hidden}}#hatter{{position:fixed;inset:0;width:100%;height:100%}}
#hatter .sc-bb1,#hatter .sc-bb2{{animation:none!important;opacity:1!important;transform:translateY(-3px) scale(1.22)!important}}#hatter .sc-bb3,#hatter .sc-bb4{{display:none}}
.f{{position:fixed;inset:0;background:linear-gradient(rgba(10,25,44,.62),rgba(10,25,44,.3) 26%,rgba(10,25,44,0) 38%)}}
h1{{position:fixed;left:0;right:0;top:{top}px;text-align:center;color:#fff;font:800 {size}px/1.12 Inter,system-ui,"Noto Sans",sans-serif;letter-spacing:-.015em;text-shadow:0 3px 18px rgba(6,18,36,.75)}}
h1 span{{display:block;font-size:{sub}px;font-weight:700;letter-spacing:0;color:#ffd9a8;margin-top:6px}}</style>
{SVG.replace('viewBox="0 -340 1200 1140"', f'viewBox="{vb}"')}<div class=f></div><h1>Magyar-Manysi<span>kezdő nyelvlecke</span></h1>"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    for name, w, h, vb, top, size, sub in [("borito", 1200, 630, "46 172 1132 594", 34, 84, 48), ("borito-allo", 1080, 1350, "312 50 580 725", 110, 124, 74)]:
        g = b.new_page(viewport={"width": w, "height": h})
        g.set_content(page(vb, top, size, sub))
        g.evaluate("t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t})", T)
        g.evaluate("document.querySelectorAll('#hatter .sc-blink').forEach(e=>e.style.display='none')")
        g.wait_for_timeout(200); g.screenshot(path=str(ROOT / "img" / f"{name}.png"))
    b.close()
