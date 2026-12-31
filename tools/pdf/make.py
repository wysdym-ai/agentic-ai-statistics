import json,re,html,sys
# Usage: python3 make.py "<Month YYYY>"  (reads blocks.json, writes stats.html; run from tools/pdf)
MONTH=sys.argv[1] if len(sys.argv)>1 else ''
B=json.load(open('blocks.json'))
URL='https://www.wysdym.ai/blog/agentic-ai-statistics-2026'
def clean(h): return re.sub(r' class="[^"]*"','',h)
out=[];sec=None;i=0;tk=0;open_grid=False
def close():
    global open_grid
    if open_grid: out.append('</div>'); open_grid=False
intro=clean(B[0]['h']); by=clean(B[1]['h'])
by=re.sub(r'\s*<a [^>]*\.pdf[^>]*>.*?</a>\s*\.?','',by).strip(); i=2
while i<len(B):
    b=B[i]
    if b['t']=='h2':
        close(); sec=html.unescape(b['h'])
        cls='h2'
        out.append('<h2 class="%s">%s</h2>'%(cls,b['h']))
        if sec=='If you only read four things': out.append('<div class="tks">'); open_grid=True
    elif b['t']=='h3':
        nxt=B[i+1] if i+1<len(B) and B[i+1]['t']=='p' else None
        h=clean(b['h'])
        if sec=='If you only read four things':
            tk+=1; out.append('<div class="tk"><b class="n">%d</b><h3>%s</h3><p>%s</p></div>'%(tk,h,clean(nxt['h']))); i+=1
        elif html.unescape(h).startswith('Stat ') and nxt:
            m=re.match(r'\s*<strong>(.*?)</strong>\s*(.*?)\s*(<a href="[^"]*">.*?</a>)?\s*$',clean(nxt['h']),re.S)
            num,title=re.match(r'Stat (\d+): (.*)',html.unescape(h),re.S).groups()
            fig,txt,src=m.group(1),m.group(2),m.group(3) or ''
            out.append('<div class="st"><div class="fig">%s</div><div><p class="no">Stat %s</p><h3>%s</h3><p>%s</p><p class="src">Source: %s</p></div></div>'%(fig,num,html.escape(title),txt,src)); i+=1
        elif sec=='Frequently asked questions' and nxt:
            out.append('<div class="fq"><h3>%s</h3><p>%s</p></div>'%(h,clean(nxt['h']))); i+=1
        else: out.append('<h3>%s</h3>'%h)
    elif b['t']=='ul':
        out.append('<ol class="pl">'+''.join('<li>%s</li>'%clean(x) for x in b['items'])+'</ol>')
    else: out.append('<p>%s</p>'%clean(b['h']))
    i+=1
close()
CSS='''
@page{size:Letter;margin:15mm 15mm 17mm}
*{box-sizing:border-box}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font:10.6pt/1.5 Inter,"Helvetica Neue",Arial,sans-serif;color:#2c2a4a}
a{color:#8d4874;text-decoration:none}
.cover{background:#2c2a4a;color:#fff;border-radius:6px;padding:26px 30px 28px;margin-bottom:20px;position:relative;overflow:hidden}
.cover .lg{display:flex;align-items:center;gap:8px;margin-bottom:26px}
.cover .lg img.c{height:30px}.cover .lg img.w{height:22px;filter:brightness(0) invert(1)}
.cover .eb{font:700 8pt/1 Inter,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:#f3d5e4;margin:0 0 12px}
.cover h1{font:800 27pt/1.08 Inter,sans-serif;letter-spacing:-.025em;margin:0 0 14px;max-width:16em}
.cover p{margin:0 0 10px;font-size:11.5pt;line-height:1.5;color:#ecebf5;max-width:44em}
.cover p.by{font-size:9pt;color:#c9c7de;margin-top:16px;padding-top:12px;border-top:1px dashed #ffffff55}
.cover p.live{font-size:9pt;color:#fff;margin:6px 0 0}.cover p.live a{color:#f3d5e4;font-weight:600}
.cover .cr{position:absolute;right:26px;top:22px;height:74px;opacity:.95}
h2.h2{font:800 17pt/1.15 Inter,sans-serif;letter-spacing:-.02em;margin:26px 0 12px;padding-top:12px;border-top:2.5px solid #2c2a4a;position:relative;break-after:avoid}
h2.h2:before{content:"";position:absolute;left:0;top:-2.5px;width:72px;height:6px;background:#8d4874}
h2.brk{break-before:page;margin-top:0}
h3{font:700 11.5pt/1.3 Inter,sans-serif;margin:16px 0 4px;break-after:avoid}
p{margin:0 0 9px}
.tks{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.tk{background:#fbeff5;border:1px solid #ecd3e0;border-radius:5px;padding:12px 14px 10px 44px;position:relative;break-inside:avoid}
.tk .n{position:absolute;left:12px;top:11px;width:22px;height:22px;border-radius:50%;background:#8d4874;color:#fff;font:700 10pt/22px Inter,sans-serif;text-align:center}
.tk h3{margin:0 0 4px;font-size:11pt}.tk p{margin:0;font-size:9.6pt;line-height:1.45}
.st{display:grid;grid-template-columns:118px 1fr;gap:16px;border:1px solid #e3d9c8;border-left:5px solid #8d4874;border-radius:5px;padding:12px 16px 10px;margin:0 0 9px;break-inside:avoid;background:#fff}
.st:nth-of-type(3n){border-left-color:#2c2a4a}
.st .fig{font:400 23pt/1.05 "Special Elite","American Typewriter",Courier,monospace;color:#8d4874;align-self:center;overflow-wrap:anywhere}
.st .no{font:700 7.5pt/1 Inter,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#5b5873;margin:0 0 4px}
.st h3{margin:0 0 4px;font-size:10.8pt}.st p{margin:0 0 4px;font-size:9.6pt;line-height:1.45}
.st .src{font-size:8pt;color:#5b5873;margin:0}.st .src a{font-weight:600}
ol.pl{list-style:none;padding:0;margin:6px 0 12px;counter-reset:p}
ol.pl li{counter-increment:p;border-top:1px solid #e3d9c8;padding:8px 0 8px 84px;position:relative;break-inside:avoid}
ol.pl li:before{content:"Pillar 0" counter(p);position:absolute;left:0;top:10px;font:700 7.5pt/1 Inter,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#8d4874}
.fq{border-top:1px solid #e3d9c8;padding:9px 0 3px;break-inside:avoid}.fq h3{margin:0 0 4px}
.end{margin-top:22px;background:#fbeff5;border-radius:6px;padding:16px 20px;break-inside:avoid;display:flex;gap:16px;align-items:center}
.end img{height:44px}.end p{margin:0;font-size:9.8pt}.end b{display:block;font-size:11pt;margin-bottom:3px}
'''
doc='''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>52 Agentic AI Statistics Every GTM Leader Should Know in 2026 | wysdym</title>
<style>%s</style></head><body>
<div class="cover"><img class="cr" src="origami-crane-wysdym.png" alt=""><div class="lg"><img class="w" src="wysdym-wordmark-magenta.svg" alt="wysdym"></div>
<p class="eb">Research roundup · Updated %s</p><h1>52 agentic AI statistics every GTM leader should know in 2026</h1>
<p>%s</p><p class="by">%s</p><p class="live">Live version with clickable sources: <a href="%s">%s</a></p></div>
%s
<div class="end"><img src="origami-crane-wysdym.png" alt=""><p><b>wysdym is the operating layer for agentic go-to-market.</b>It gives every AI agent shared intelligence, governance and the ability to improve together. Read the live version of this roundup at <a href="%s">wysdym.ai/blog/agentic-ai-statistics-2026</a>.</p></div>
</body></html>'''%(CSS,MONTH,intro,by,URL,URL.replace('https://',''),'\n'.join(out),URL)
open('stats.html','w').write(doc)
print(len(out), doc.count('class="st"'), doc.count('class="tk"'), doc.count('class="fq"'), 'Wysdym' in doc, 'gtmstats' in doc)
