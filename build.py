#!/usr/bin/env python3
"""Build pettyspiteful.com (Will, 26 Dec 2026).
Reads ../rude-gifts-site/designs.json, takes every design with "b": "Petty Spiteful",
copies its paper image (ps-social/) and T-shirt mockup (img/) into img/, writes index.html.
Style of each design: STYLE below (from claude/merch-petty-spiteful-social.md); add new ones there."""
import json, os, shutil, html
R = os.path.dirname(os.path.abspath(__file__)) + "/"
RG = R + "../rude-gifts-site/"
STYLE = {"B0HWF5GSBD": "Sassy", "B0HWF78X43": "Sassy", "B0HWF4X57S": "Sassy"}
D = [d for d in json.load(open(RG + "designs.json")) if d.get("b") == "Petty Spiteful"]
os.makedirs(R + "img", exist_ok=True)
cards = []
for d in D:
    a = d["us"]
    shutil.copy(RG + f"ps-social/{a}.jpg", R + f"img/{a}-paper.jpg")
    shutil.copy(RG + f"ps-mock/{a}.jpg", R + f"img/{a}-shirt.jpg")
    t = html.escape(d["t"])
    uk = f'<a class="btn uk" href="https://www.amazon.co.uk/dp/{d["uk"]}" rel="nofollow" target="_blank">Amazon UK</a>' if d.get("uk") else ""
    cards.append(f'''<article class="card boil-hover">
<span class="style">{STYLE.get(a, "Petty")}</span>
<div class="pic"><img src="img/{a}-paper.jpg" alt="{t} design" loading="lazy"><img class="shirt" src="img/{a}-shirt.jpg" alt="{t} T-shirt" loading="lazy"></div>
<h3>{t}</h3>
<div class="buy"><a class="btn" href="https://www.amazon.com/dp/{a}" rel="nofollow" target="_blank">Amazon US</a>{uk}</div>
</article>''')
live = {STYLE.get(d["us"]) for d in D}
def soon(s): return "<small>On the shelf now</small>" if s in live else "<small>Crawling out soon</small>"
page = open(R + "template.html").read()
page = page.replace("{{CARDS}}", "\n".join(cards)).replace("{{COUNT}}", str(len(D)))
for s in ["Sassy", "Mean", "Spite", "Ew"]:
    page = page.replace("{{%s}}" % s.upper(), soon(s))
open(R + "index.html", "w").write(page)
print(len(D), "designs")
