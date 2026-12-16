"""各ページの「## 参考文献」を集めて、付録「文献一覧」（appendix/04-references.md）を作り直す。

使い方: python scripts/build_references.py
同じ文献（doi か ISBN、なければ書誌の前半）をまとめ、引用しているページへのリンクを添える。
ページを書き足したら走らせる。
"""
import re
from pathlib import Path

from tree import TREE

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "src" / "content" / "docs"
OUT = DOCS / "appendix" / "04-references.md"

HEAD = """---
title: 文献一覧｜この本で引用した文献
description: この本の各ページで引用した論文・本・報告書を、著者名の順にまとめた一覧です。それぞれの文献を引用しているページへのリンクを添えています。
status: review
sources:
  - 'この本の各ページの参考文献をまとめたもの'
sidebar:
  label: 文献一覧
  order: 4
---

この本の各ページで引用した文献を、著者名の順にまとめました。それぞれの文献のあとに、その文献を引用しているページを示します。書誌は各ページの参考文献の書き方のままです。同じ文献でも、ページによって参照している章が違うときは、別の行になっています。

このページはスクリプト（scripts/build_references.py）で各ページから作っています。

"""


def page_title(path: Path) -> str:
    t = path.read_text(encoding="utf-8")
    m = re.search(r"^title:\s*(.+)$", t, re.M)
    title = m.group(1).strip() if m else path.stem
    return title.split("｜")[0]


def key_of(ref: str) -> str:
    m = re.search(r"doi:\s*(\S+)", ref)
    if m:
        return m.group(1).rstrip(".").lower()
    return re.sub(r"\W+", "", ref.lower())


def main() -> None:
    refs: dict[str, dict] = {}
    for d, pages in TREE:
        for slug, _ in pages:
            for ext in (".mdx", ".md"):
                p = DOCS / d / f"{slug}{ext}"
                if p.exists():
                    break
            else:
                continue
            if p == OUT:
                continue
            t = p.read_text(encoding="utf-8")
            if "## 参考文献" not in t:
                continue
            sec = t.split("## 参考文献", 1)[1]
            sec = re.split(r"\n## ", sec)[0]
            url = f"../../{d}/{slug}/".replace("/index/", "/")
            for line in sec.splitlines():
                if not line.startswith("- "):
                    continue
                ref = line[2:].strip()
                k = key_of(ref)
                e = refs.setdefault(k, {"ref": ref, "pages": []})
                if len(ref) > len(e["ref"]):
                    e["ref"] = ref
                link = f"[{page_title(p)}]({url})"
                if link not in e["pages"]:
                    e["pages"].append(link)
    items = sorted(refs.values(), key=lambda e: e["ref"].lower())
    body = "\n".join(f"- {e['ref']}  \n  引用：{'、'.join(e['pages'])}" for e in items)
    OUT.write_text(HEAD + f"全 {len(items)} 件。\n\n" + body + "\n", encoding="utf-8")
    print(len(items), "件")


if __name__ == "__main__":
    main()
