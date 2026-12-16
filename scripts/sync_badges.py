"""status に合わせて目次（サイドバー）の印をそろえる。stub=準備中、draft/review=確認中、done=印なし。何度回してもよい。"""
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "src" / "content" / "docs"
BADGE = {"stub": ("準備中", "default"), "draft": ("確認中", "caution"), "review": ("確認中", "caution")}


def main() -> None:
    changed = 0
    for p in DOCS.rglob("*.md"):
        text = p.read_text(encoding="utf-8")
        m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
        if not m:
            continue
        fm = m.group(1)
        st = re.search(r"^status:\s*(\w+)", fm, re.M)
        status = st.group(1) if st else "stub"
        # 既存の badge を消す
        fm2 = re.sub(r"^  badge:\n(?:    .*\n?)+", "", fm + "\n", flags=re.M).rstrip("\n")
        if status in BADGE:
            label, variant = BADGE[status]
            block = f"  badge:\n    text: {label}\n    variant: {variant}"
            if re.search(r"^sidebar:", fm2, re.M):
                fm2 = re.sub(r"^sidebar:\s*$", "sidebar:\n" + block, fm2, count=1, flags=re.M)
            else:
                fm2 += "\nsidebar:\n" + block
        if fm2 != fm:
            p.write_text(text.replace(fm, fm2, 1), encoding="utf-8")
            changed += 1
    print(f"{changed} ページの印を更新")


if __name__ == "__main__":
    main()
