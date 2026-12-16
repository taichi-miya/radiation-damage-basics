"""ページに図の部品を差し込む。.md なら .mdx に改名（git mv）し、frontmatter の後に import を足す。
差し込む位置は「この行の直後」で指定する（行の頭の文字列で一意に決まること）。

使い方: python scripts/insert_figures.py <ページの相対パス（拡張子なし）>
図の定義は下の PLAN に書く。同じ図が既に入っていれば飛ばす。
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "src" / "content" / "docs"

PLAN = {
    "basics/01-interaction": [
        ("DamageTimeline", "Was は上の表の 3 行目まで", "<DamageTimeline />"),
        ("CollisionDiagram", "質量 $m$ の粒子がエネルギー $E$ で", "<CollisionDiagram />"),
        ("EnergyTransferCalc", "（質量数を使って式から計算した。", "下の計算で、粒子・エネルギー・原子を変えて、原子をはじき出せるかを確かめられます。電子を選ぶと、後で説明する相対論の式で計算します。\n\n<EnergyTransferCalc />"),
    ],
    "basics/03-displacement-cascade": [
        ("DisplacementCurve", r"この式を使うのは $T_\mathrm{dam} \ge 2E_d/0.8$ の範囲で", "下のグラフで、3 つの式のはじき出し数を比べられます。\n\n<DisplacementCurve />"),
    ],
    "basics/04-point-defects-kinetics": [
        ("HomologousScale", "（$T_m$ は融点 [K]。温度は目安で", '<HomologousScale mode="stages" />'),
    ],
    "basics/05-microstructure": [
        ("HomologousScale", "（$T_m$ は融点 [K]。回復段階との関係は", '<HomologousScale mode="microstructure" />'),
    ],
    "basics/07-irradiation-conditions": [
        ("TempShiftCalc", "（$E_m^v = 1.3$ eV、$E_f^v = 1.9$ eV として", "下の計算で、条件を変えて温度シフトを確かめられます。\n\n<TempShiftCalc />"),
    ],
    "basics/02-stopping-power": [
        ("StoppingCurve", "（Was 2007, Eq. 1.149–1.151 と Eq. 1.170–1.171 から計算。", "下のグラフで、イオンと標的を変えて、2 つの阻止能の大きさの関係を確かめられます。\n\n<StoppingCurve />"),
    ],
}


def depth_prefix(rel: str) -> str:
    return "../" * (rel.count("/") + 2)  # src/content/docs/<rel> から src/ へ


def main(rel: str) -> None:
    md, mdx = DOCS / f"{rel}.md", DOCS / f"{rel}.mdx"
    if md.exists():
        subprocess.run(["git", "mv", str(md), str(mdx)], check=True, cwd=ROOT)
    text = mdx.read_text(encoding="utf-8")
    lines = text.split("\n")
    # frontmatter の終わり
    end = lines.index("---", 1)
    imports = []
    for comp, anchor, body in PLAN[rel]:
        imp = f"import {comp} from '{depth_prefix(rel)}components/figures/{comp}.astro';"
        if imp not in text:
            imports.append(imp)
        if f"<{comp} " in text or f"<{comp}/>" in text:
            continue
        idx = [i for i, l in enumerate(lines) if l.startswith(anchor)]
        if len(idx) != 1:
            raise SystemExit(f"{rel}: 「{anchor}」が {len(idx)} 行")
        lines[idx[0]:idx[0] + 1] = [lines[idx[0]], "", *body.split("\n")]
    if imports:
        lines[end + 1:end + 1] = ["", *imports]
    mdx.write_bytes("\n".join(lines).encode("utf-8"))
    print("ok:", rel, len(imports), "imports")


if __name__ == "__main__":
    for r in sys.argv[1:]:
        main(r)
