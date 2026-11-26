#!/usr/bin/env python3
"""Build a single-file version of the app.

Embeds src/curriculum.json into src/index.html so the app works as one file:
- docs/index.html            -> GitHub Pages (browser version)
- dist/TagesPlan-Deutsch-vX.html -> release download / add to Claude
Usage: python3 tools/build.py
"""
import json, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
html = (root / "src/index.html").read_text(encoding="utf-8")
data = json.loads((root / "src/curriculum.json").read_text(encoding="utf-8"))
version = re.search(r"const VERSION='([^']+)'", html).group(1)

blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
tag = f'<script type="application/json" id="curriculum-data">{blob}</script>\n'
marker = "<script>\n{"
assert marker in html, "main script marker not found"
out = html.replace(marker, tag + marker, 1)

(root / "docs").mkdir(exist_ok=True)
(root / "dist").mkdir(exist_ok=True)
(root / "docs/index.html").write_text(out, encoding="utf-8")
(root / f"dist/TagesPlan-Deutsch-v{version}.html").write_text(out, encoding="utf-8")
print(f"Built v{version}: docs/index.html and dist/TagesPlan-Deutsch-v{version}.html")
