#!/usr/bin/env python3
"""Render the share card and LinkedIn stat squares for gtmstats.wysdym.ai.

Usage: python3 tools/social/build-social.py tools/social/cards.json <out_dir> [chrome_path]
Needs headless Chromium plus the Inter and Instrument Serif fonts installed locally.
"""
import json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))

spec = json.load(open(sys.argv[1], encoding="utf-8"))
out_dir = sys.argv[2]
chrome = sys.argv[3] if len(sys.argv) > 3 else None
if not chrome:
    for root, _dirs, files in os.walk("/opt/pw-browsers"):
        if "chrome" in files and root.count("/") < 5:
            chrome = os.path.join(root, "chrome")
            break
if not chrome:
    sys.exit("chrome not found; pass its path as the third argument")
os.makedirs(out_dir, exist_ok=True)

index_html = open(os.path.join(REPO, "index.html"), encoding="utf-8").read()
logo_symbol = re.search(r'<symbol id="wysdym-logo"[^>]*>.*?</symbol>', index_html, re.S).group(0)
LOGO = f'<svg xmlns="http://www.w3.org/2000/svg" style="display:none">{logo_symbol}</svg>'

BASE_CSS = """
* { margin:0; padding:0; box-sizing:border-box; }
html, body { width:%(w)dpx; height:%(h)dpx; overflow:hidden; }
body { font-family:'Inter', sans-serif; -webkit-font-smoothing:antialiased; color:#fff; }
.serif { font-family:'Instrument Serif', serif; font-style:italic; font-weight:400; }
"""

def og_card(c):
    w, h = 1200, 630
    css = BASE_CSS % {"w": w, "h": h} + """
body { background:#161517; }
.bg { position:absolute; inset:0; background:radial-gradient(ellipse 70% 60% at 85% 0%, rgba(186,98,150,0.22), transparent 60%); }
.wrap { position:relative; padding:58px 64px; height:100%; display:flex; flex-direction:column; }
.logo svg { height:40px; width:auto; }
h1 { margin-top:52px; font-size:66px; font-weight:800; line-height:1.08; letter-spacing:-0.035em; max-width:1040px; }
h1 .serif { color:#c97aa6; }
.pillars { margin-top:22px; font-size:19px; font-weight:700; letter-spacing:0.18em; text-transform:uppercase; color:#c97aa6; }
.badge { display:inline-block; margin-top:30px; background:#ffe066; color:#1b1b1b; font-size:19px; font-weight:700; padding:7px 14px; border-radius:4px; }
.foot { margin-top:auto; display:flex; justify-content:space-between; font-size:22px; font-weight:700; }
.foot .l { color:#a3d5ff; } .foot .r { color:#c97aa6; }
"""
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{LOGO}
<div class="bg"></div><div class="wrap">
<div class="logo"><svg viewBox="0 0 600 140"><use href="#wysdym-logo"/></svg></div>
<h1>{c.get("headline", '52 agentic AI statistics <span class="serif">every GTM leader</span> should know in 2026')}</h1>
<div class="pillars">Learning · Skills · Connectivity · Governance · Observability</div>
<div><span class="badge">{c["badge"]}</span></div>
<div class="foot"><span class="l">gtmstats.wysdym.ai</span><span class="r">the operating layer for agentic GTM</span></div>
</div></body></html>"""
    return html, w, h

def square(c):
    w = h = 1080
    css = BASE_CSS % {"w": w, "h": h} + """
body { background:#2c2a4a; }
.bar { position:absolute; top:0; left:0; right:0; height:8px; background:#BA6296; }
.wrap { position:absolute; inset:0; padding:84px 90px 72px; display:flex; flex-direction:column; align-items:center; text-align:center; }
.kicker { font-size:22px; font-weight:700; letter-spacing:0.16em; text-transform:uppercase; color:#D3B1C2; }
.fig { margin-top:auto; font-size:%(figsize)dpx; font-weight:800; letter-spacing:-0.04em; line-height:1; color:#BA6296; }
.desc { margin-top:34px; font-size:38px; font-weight:500; line-height:1.3; color:#fff; max-width:880px; }
.src { margin-top:30px; font-size:21px; color:#D3B1C2; }
.rule { margin-top:34px; width:200px; height:3px; border-radius:2px; background:rgba(186,98,150,0.45); }
.foot { margin-top:auto; width:100%%; display:flex; justify-content:space-between; align-items:flex-end; }
.foot svg { height:42px; width:auto; }
.foot .u { font-size:22px; font-weight:700; color:#a3d5ff; }
""" % {"figsize": c.get("figsize", 190)}
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{LOGO}
<div class="bar"></div><div class="wrap">
<div class="kicker">{c.get("kicker", "52 agentic AI statistics · December 2026")}</div>
<div class="fig">{c["fig"]}</div>
<div class="desc">{c["desc"]}</div>
<div class="src">Source: {c["src"]}</div>
<div class="rule"></div>
<div class="foot"><svg viewBox="0 0 600 140"><use href="#wysdym-logo"/></svg><span class="u">gtmstats.wysdym.ai</span></div>
</div></body></html>"""
    return html, w, h

def cover(c):
    w = h = 1080
    css = BASE_CSS % {"w": w, "h": h} + """
body { background:#161517; }
.bg { position:absolute; inset:0; background:radial-gradient(ellipse 80% 55% at 50% -5%, rgba(186,98,150,0.26), transparent 62%); }
.wrap { position:absolute; inset:0; padding:88px 84px 76px; display:flex; flex-direction:column; }
.logo svg { height:46px; width:auto; }
.n { margin-top:150px; font-size:230px; font-weight:800; letter-spacing:-0.05em; line-height:0.9; color:#ffe066; }
h1 { margin-top:26px; font-size:60px; font-weight:800; line-height:1.1; letter-spacing:-0.03em; }
h1 .serif { color:#c97aa6; }
.badge { display:inline-block; margin-top:34px; background:#ffe066; color:#1b1b1b; font-size:22px; font-weight:700; padding:8px 16px; border-radius:4px; }
.foot { margin-top:auto; display:flex; justify-content:space-between; font-size:23px; font-weight:700; }
.foot .l { color:#a3d5ff; } .foot .r { color:#c97aa6; }
"""
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{LOGO}
<div class="bg"></div><div class="wrap">
<div class="logo"><svg viewBox="0 0 600 140"><use href="#wysdym-logo"/></svg></div>
<div class="n">52</div>
<h1>agentic AI statistics <span class="serif">every GTM leader</span> should know</h1>
<div><span class="badge">{c["badge"]}</span></div>
<div class="foot"><span class="l">gtmstats.wysdym.ai</span><span class="r">source-linked · free</span></div>
</div></body></html>"""
    return html, w, h

RENDER = {"og": og_card, "square": square, "cover": cover}

for card in spec["cards"]:
    html, w, h = RENDER[card["type"]](card)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html)
        src = f.name
    out = os.path.join(out_dir, card["file"])
    subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    f"--window-size={w},{h}", "--force-device-scale-factor=1", "--virtual-time-budget=5000",
                    f"--screenshot={out}", f"file://{src}"], check=True, capture_output=True)
    os.unlink(src)
    print("wrote", out, os.path.getsize(out), "bytes")
