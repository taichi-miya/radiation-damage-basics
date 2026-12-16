"""全ページの検査。draft 以上で出典が無いページ、tree.py に無いページ・tree.py にあって無いページを落とす。"""
import re
import sys
from pathlib import Path

from tree import TREE

DOCS = Path(__file__).resolve().parent.parent / "src" / "content" / "docs"
FM = re.compile(r"^---\n(.*?)\n---", re.S)


def frontmatter(text: str) -> str:
    m = FM.match(text.replace("\r\n", "\n"))
    return m.group(1) if m else ""


def main() -> int:
    errs = []
    # .md と .mdx を区別しない（地図などの部品を使うページは .mdx）
    expected = {f"{d}/{s}" for d, pages in TREE for s, _ in pages}
    files = {p.relative_to(DOCS).with_suffix("").as_posix(): p.relative_to(DOCS).as_posix()
             for p in list(DOCS.rglob("*.md")) + list(DOCS.rglob("*.mdx"))
             if not p.relative_to(DOCS).as_posix().startswith(("en/", "zz-"))}
    files.pop("index", None)
    found = set(files)
    for x in sorted(expected - found):
        errs.append(f"{x}: tree.py にあるがファイルが無い")
    for x in sorted(found - expected):
        errs.append(f"{x}: tree.py に無い")
    for rel in sorted(found & expected):
        fm = frontmatter((DOCS / files[rel]).read_text(encoding="utf-8"))
        st = re.search(r"^status:\s*(\w+)", fm, re.M)
        status = st.group(1) if st else "stub"
        has_src = re.search(r"^sources:\s*\n\s+-\s*\S", fm, re.M)
        if status != "stub" and not has_src:
            errs.append(f"{rel}: status={status} なのに sources が無い")
        if status == "review" and not re.search(r"^banner:", fm, re.M):
            errs.append(f"{rel}: status=review なのに「確認中」の banner が無い")
    for e in errs:
        print(e)
    print("OK" if not errs else f"{len(errs)} 件")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
