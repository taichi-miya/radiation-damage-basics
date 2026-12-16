"""参考文献の一覧の本に ISBN、DOI が抜けている論文に doi を書き足す（リンクは組み立て時に自動で付く）。
ISBN は Open Library、DOI は Crossref で 12/16 に確認した値。1979 年の石野『照射損傷』は ISBN 制度の前なので付けない。
"""
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "src" / "content" / "docs"

RULES = [
    ("Was GS. *Fundamentals of Radiation Materials Science: Metals and Alloys*. Springer (2007)", "ISBN 978-3-540-49471-3"),
    ("Hellborg R (Ed.). *Electrostatic Accelerators: Fundamentals and Applications*. Springer (2005)", "ISBN 978-3-540-23983-3"),
    ("Ziegler JF, Biersack JP, Ziegler MD. *SRIM – The Stopping and Range of Ions in Matter*. SRIM Co. (2008)", "ISBN 978-0-9654207-1-6"),
    ("Barry AL, Lehmann B, Fritsch D, Bräunig D.", "doi:10.1109/23.124082"),
    ("Matsuyama S, et al. Upgrading of the 4.5 MV Dynamitron", "doi:10.1016/j.nimb.2009.03.028"),
]


def fix_refs(block: str) -> str:
    out = []
    for line in block.split("\n"):
        if line.startswith("- "):
            for head, ident in RULES:
                if head in line and ident not in line:
                    line = line.rstrip()
                    line = line + ("" if line.endswith(".") else ".") + f" {ident}"
        out.append(line)
    return "\n".join(out)


for p in sorted(list(DOCS.rglob("*.md")) + list(DOCS.rglob("*.mdx"))):
    text = p.read_text(encoding="utf-8")
    m = re.search(r"^## 参考文献\n", text, re.M)
    if not m:
        continue
    start = m.end()
    nxt = re.search(r"^## ", text[start:], re.M)
    end = start + nxt.start() if nxt else len(text)
    new = text[:start] + fix_refs(text[start:end]) + text[end:]
    if new != text:
        p.write_bytes(new.encode("utf-8"))
        print("updated:", p.relative_to(DOCS))
