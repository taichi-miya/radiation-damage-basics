"""論文 PDF をページ区切り付きのテキストにし、ライセンス（CC BY かどうか）を判定する。

使い方: python scripts/pdf2txt.py <出力フォルダ> <名前=PDFのパス> [<名前=PDFのパス> ...]
出力: <出力フォルダ>/<名前>.txt（各ページの頭に「==== p.N ====」）
"""
import re
import sys
from pathlib import Path

import fitz

TESSDATA = Path(r"C:\Program Files\Tesseract-OCR\tessdata")


def license_of(text: str) -> str:
    t = text.lower()
    if "creativecommons" in t or "creative commons" in t:
        if re.search(r"by-nc|non-?commercial", t):
            return "CC BY-NC など（図は使わない）"
        return "CC BY"
    return "CC ではない"


def main() -> None:
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for arg in sys.argv[2:]:
        name, path = arg.split("=", 1)
        doc = fitz.open(path)
        parts = []
        for i, p in enumerate(doc):
            t = p.get_text()
            if len(t.strip()) < 50 and TESSDATA.exists():  # スキャン版のページは OCR で読む
                t = p.get_textpage_ocr(language="eng", dpi=300, full=True, tessdata=str(TESSDATA)).extractText()
            parts.append(f"==== p.{i + 1} ====\n{t}")
        text = "\n".join(parts)
        (out / f"{name}.txt").write_text(text, encoding="utf-8")
        print(f"{name}\t{len(doc)}p\t{len(text)}字\t{license_of(text)}")


if __name__ == "__main__":
    main()
