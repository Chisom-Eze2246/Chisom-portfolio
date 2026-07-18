#!/usr/bin/env python3
"""Build Chisom's portfolio — extended edition."""
import pathlib

P = pathlib.Path("assets/profile-datauri.txt").read_text()
WI = pathlib.Path("assets/webide-datauri.txt").read_text()
DK = pathlib.Path("assets/designkit-datauri.txt").read_text()
WA = pathlib.Path("assets/wasm-datauri.txt").read_text()
CO = pathlib.Path("assets/collab-datauri.txt").read_text()

# Read the template
template = pathlib.Path("template.html").read_text()

# Replace placeholders
html = template.replace('__P__', P).replace('__WI__', WI).replace('__WA__', WA).replace('__DK__', DK).replace('__CO__', CO)

pathlib.Path("index.html").write_text(html)
print(f"Built: {len(html)/1024:.0f}KB")
