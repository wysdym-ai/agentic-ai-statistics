#!/usr/bin/env python3
"""Turn the live stats post HTML into blocks.json for make.py.

Usage: python3 extract.py post.html blocks.json
"""
import json, re, sys

s = open(sys.argv[1], encoding="utf-8").read()
m = re.search(r'data-framer-name="Article Column">\s*<div[^>]*data-framer-component-type="RichTextContainer"[^>]*>(.*?)</div>\s*</article>', s, re.S)
if not m:
    sys.exit("article body not found: the post markup changed")
body = re.sub(r"<!--.*?-->", "", m.group(1), flags=re.S)
body = re.sub(r'\s(?:dir|target|rel|data-[a-z-]+)="[^"]*"', "", body)
body = re.sub(r'(<[a-z0-9]+\b[^>]*?)\s(?:rel|dir|target)(?=[\s>])', r'\1', body)
blocks = []
for t, inner in re.findall(r"<(h2|h3|p|ul)\b[^>]*>(.*?)</\1>", body, re.S):
    if t == "ul":
        items = [re.sub(r"^<p[^>]*>|</p>$", "", li.strip()) for li in re.findall(r"<li\b[^>]*>(.*?)</li>", inner, re.S)]
        blocks.append({"t": "ul", "items": items})
    else:
        blocks.append({"t": t, "h": inner.strip()})
json.dump(blocks, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
stats = sum(1 for b in blocks if b["t"] == "h3" and re.match(r"Stat \d+:", b["h"]))
print(len(blocks), "blocks,", stats, "stats")
if stats != 52:
    sys.exit("expected 52 stats, found %d" % stats)
