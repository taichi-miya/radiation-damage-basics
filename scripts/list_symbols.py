"""本文の $...$ の数式に出てくる記号を数え、どのページで使われているかを表示する（記号表を作るための下調べ）。

使い方: python scripts/list_symbols.py [件数]
"""
import collections
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DOCS = Path(__file__).resolve().parent.parent / "src" / "content" / "docs"
n = int(sys.argv[1]) if len(sys.argv) > 1 else 100
c = collections.Counter()
where = collections.defaultdict(set)
for f in DOCS.rglob("*.md*"):
    t = f.read_text(encoding="utf-8")
    t = re.sub(r"\$\$.*?\$\$", "", t, flags=re.S)
    for m in re.findall(r"\$([^$\n]{1,30})\$", t):
        k = m.strip()
        c[k] += 1
        where[k].add(f.relative_to(DOCS).with_suffix("").as_posix())
for k, v in c.most_common(n):
    print(v, k, "|", ", ".join(sorted(where[k])[:3]))
