import sys, importlib, importlib.util
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import build, OUT, plain
mods = [m for m in ["pages_a","pages_b","pages_c"] if importlib.util.find_spec(m)]
PAGES = []
for m in mods: PAGES += importlib.import_module(m).PAGES
ORDER = [("turning.html","旋削")] + [(p["slug"]+".html", plain(p["title"])) for p in PAGES]
for i, p in enumerate(PAGES):
    idx = i + 1
    prev = ORDER[idx-1]; nxt = ORDER[idx+1] if idx+1 < len(ORDER) else None
    open(OUT + p["slug"] + ".html", "w", encoding="utf-8").write(build(p, prev, nxt))
    print("wrote", p["slug"])
