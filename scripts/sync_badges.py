"""status に合わせて目次（サイドバー）の見え方をそろえる。印（badge）は出さず、stub（執筆前）のページだけ
sidebar.attrs に class: rd-stub を付けて文字を薄くする。確認中かどうかはページ上部の 1 行で示す。何度回してもよい。"""
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "src" / "content" / "docs"


def main() -> None:
    changed = 0
    for p in list(DOCS.rglob("*.md")) + list(DOCS.rglob("*.mdx")):
        rel = p.relative_to(DOCS).as_posix()
        if rel == "index.mdx" or rel.startswith("zz-"):
            continue
        text = p.read_text(encoding="utf-8")
        m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
        if not m:
            continue
        fm = m.group(1)
        st = re.search(r"^status:\s*(\w+)", fm, re.M)
        status = st.group(1) if st else "stub"
        fm2 = re.sub(r"^  (badge|attrs):\r?\n(?:    .*\r?\n?)+", "", fm + "\n", flags=re.M).rstrip("\r\n")
        if status == "stub":
            block = "  attrs:\n    class: rd-stub"
            if re.search(r"^sidebar:", fm2, re.M):
                fm2 = re.sub(r"^sidebar:\s*$", "sidebar:\n" + block, fm2, count=1, flags=re.M)
            else:
                fm2 += "\nsidebar:\n" + block
        if fm2 != fm:
            p.write_text(text.replace(fm, fm2, 1), encoding="utf-8")
            changed += 1
    print(f"{changed} ページを更新")


if __name__ == "__main__":
    main()
