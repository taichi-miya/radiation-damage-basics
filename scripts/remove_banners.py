"""frontmatter の banner（「確認中」の帯）を全ページから外す。12/16 本人指示「帯の説明はいらない」。"""
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "src" / "content" / "docs"
PAT = re.compile(r"^banner:\n(?:[ \t]+.*\n)+", re.M)

for p in sorted(list(DOCS.rglob("*.md")) + list(DOCS.rglob("*.mdx"))):
    text = p.read_text(encoding="utf-8")
    new, n = PAT.subn("", text, count=1)
    if n:
        p.write_bytes(new.encode("utf-8"))
        print("removed:", p.relative_to(DOCS))
