"""論文の PDF から図を切り出して public/figures/papers/ に保存する（CC BY などのオープンアクセスの論文に限る）。

使い方: python scripts/crop_paper_fig.py <PDF> <ページ番号(0始まり)> <図の説明の書き出し（例 "Figure 1."）> <保存名.png> [dpi]
図の説明の上にある画像をまとめた範囲を切り出す。範囲を手で決めたいときは、図の説明の代わりに "x0,y0,x1,y1" を渡す。
"""
import sys
from pathlib import Path

import fitz

OUT = Path(__file__).resolve().parent.parent / "public" / "figures" / "papers"


def main() -> None:
    pdf, page, key, name = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    dpi = int(sys.argv[5]) if len(sys.argv) > 5 else 200
    p = fitz.open(pdf)[page]
    if key.count(",") == 3:
        rect = fitz.Rect(*map(float, key.split(",")))
    else:
        cap = [b for b in p.get_text("blocks") if b[4].strip().startswith(key)]
        if not cap:
            raise SystemExit(f"見つからない: {key}")
        cy = cap[0][1]
        imgs = []
        for img in p.get_images(full=True):
            for r in p.get_image_rects(img[0]):
                if r.y1 <= cy + 3 and r.height > 20:
                    imgs.append(r)
        if not imgs:
            raise SystemExit("図の説明の上に画像がない。範囲を x0,y0,x1,y1 で渡す")
        # 図の説明に近い順につながっている画像だけを取る
        imgs.sort(key=lambda r: -r.y1)
        rect = fitz.Rect(imgs[0])
        for r in imgs[1:]:
            if r.y1 >= rect.y0 - 25:
                rect |= r
        rect = fitz.Rect(rect.x0 - 2, rect.y0 - 2, rect.x1 + 2, min(rect.y1 + 2, cy))
    OUT.mkdir(parents=True, exist_ok=True)
    pix = p.get_pixmap(dpi=dpi, clip=rect)
    pix.save(OUT / name)
    print(name, pix.width, pix.height, [round(v) for v in rect])


if __name__ == "__main__":
    main()
