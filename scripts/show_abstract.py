"""pdf2txt.py で作ったテキストの要旨（Abstract から N 字）を表示する。

使い方: python scripts/show_abstract.py <字数> <テキスト> [<テキスト> ...]
"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
n = int(sys.argv[1])
for p in sys.argv[2:]:
    t = Path(p).read_text(encoding="utf-8")
    i = max(t.lower().find("abstract"), 0)
    print(f"=== {Path(p).stem}")
    print(re.sub(r"\s+", " ", t[i:i + n]))
