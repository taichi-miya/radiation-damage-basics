"""tree.py から空ページ（status: stub）を作る。既にあるページは触らない。"""
from pathlib import Path

from tree import TREE

DOCS = Path(__file__).resolve().parent.parent / "src" / "content" / "docs"


def main() -> None:
    made = 0
    for d, pages in TREE:
        for order, (slug, title) in enumerate(pages, 1):
            p = DOCS / d / f"{slug}.md"
            if p.exists() or p.with_suffix(".mdx").exists():
                continue
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(
                f"---\ntitle: {title}\nstatus: stub\nsidebar:\n  order: {order}\n---\n\n"
                ":::note\nこのページは執筆前です。\n:::\n",
                encoding="utf-8")
            made += 1
    print(f"{made} ページ作成")


if __name__ == "__main__":
    main()
