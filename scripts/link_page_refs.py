"""本文の「〇〇」のページ という参照を、そのページへの相対リンクにする（何度走らせても同じ結果）。

使い方: python scripts/link_page_refs.py [--check]
  --check: 書き換えずに、リンクにした数と、対応表にない名前を表示する。
"""
import re
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "src" / "content" / "docs"

PAGES = {
    "放射線と物質の相互作用": "basics/01-interaction",
    "阻止能": "basics/02-stopping-power",
    "はじき出しとカスケード": "basics/03-displacement-cascade",
    "点欠陥・拡散・反応速度論": "basics/04-point-defects-kinetics",
    "微細組織の変化": "basics/05-microstructure",
    "特性の変化": "basics/06-property-changes",
    "照射の場と条件": "basics/07-irradiation-conditions",
    "セラミックスに特有の論点": "ceramics/01-ceramics-specific",
    "非晶質化": "ceramics/phenomena/01-amorphization",
    "照射誘起膨張": "ceramics/phenomena/02-swelling",
    "照射誘起流動・クリープ": "ceramics/phenomena/03-radiation-induced-flow",
    "電子励起効果とイオントラック": "ceramics/phenomena/04-electronic-excitation",
    "熱伝導の低下": "ceramics/phenomena/05-thermal-conductivity",
    "機械特性の変化": "ceramics/phenomena/06-mechanical",
    "SiC": "ceramics/materials/01-sic",
    "Al₂O₃": "ceramics/materials/02-al2o3",
    "MgAl₂O₄": "ceramics/materials/03-mgal2o4",
    "ZrO₂・YSZ": "ceramics/materials/04-zro2-ysz",
    "SiO₂": "ceramics/materials/05-sio2",
    "UO₂": "ceramics/materials/06-uo2",
    "窒化物": "ceramics/materials/07-nitrides",
    "MAX 相": "ceramics/materials/08-max-phases",
    "インストール": "srim/00-install",
    "インストールと最初の計算": "srim/00-install",
    "SRIM の中身": "srim/01-what-is-srim",
    "入力": "srim/02-input",
    "入力画面と各項目": "srim/02-input",
    "計算モード": "srim/03-calculation-modes",
    "出力ファイルの読み方": "srim/04-output-files",
    "解析の実務": "srim/05-analysis",
    "高速化と SRIM Studio": "srim/06-srim-studio",
    "FAQ・トラブル": "srim/07-faq",
    "加速器の種類": "experiments/accelerators/01-accelerator-types",
    "イオン源": "experiments/accelerators/02-ion-sources",
    "エネルギーの校正": "experiments/accelerators/04-energy-calibration",
    "日本国内の加速器施設": "experiments/facilities/01-japan-accelerators",
    "中性子照射の方法": "experiments/facilities/02-neutron-irradiation",
    "電流と照射量の測り方": "experiments/practice/01-beam-current-fluence",
    "真空とフランジ": "experiments/practice/02-vacuum-flanges",
    "試料の加熱": "experiments/practice/03-heating",
    "温度の測り方": "experiments/practice/04-temperature",
    "窓材料": "experiments/practice/05-windows",
    "ビームの輸送と制御": "experiments/accelerators/03-beam-transport",
    "研究用原子炉": "experiments/facilities/03-research-reactors",
    "照射材の機械試験": "experiments/testing/01-mechanical-tests",
    "微小試験": "experiments/testing/02-micro-tests",
}

# 「A」のページ、「A」と「B」のページ、「A」「B」と材料別のページ などのまとまり
GROUP = re.compile(r"(?:\[?「[^「」\n]{1,30}」(?:\]\([^)]*\))?(?:と|、|・)?)+(?:と[^「」\s]{1,6})?のページ")
ONE = re.compile(r"(?<!\[)「([^「」\n]{1,30})」(?!\]\()")


def rel(src: Path, target: str) -> str:
    here = src.relative_to(DOCS).with_suffix("")
    depth = len(here.parts) - (1 if here.name == "index" else 0)
    return "../" * depth + target + "/"


def fix_line(src: Path, line: str, unknown: set) -> tuple[str, int]:
    n = 0
    self_target = src.relative_to(DOCS).with_suffix("").as_posix()

    def one(m: re.Match) -> str:
        nonlocal n
        name = m.group(1)
        target = PAGES.get(name)
        if target is None:
            unknown.add(name)
            return m.group(0)
        if target == self_target:
            return m.group(0)
        n += 1
        return f"[「{name}」]({rel(src, target)})"

    out = GROUP.sub(lambda g: ONE.sub(one, g.group(0)), line)
    return out, n


def main() -> None:
    check = "--check" in sys.argv
    total, unknown = 0, set()
    for f in sorted(DOCS.rglob("*.md*")):
        text = f.read_text(encoding="utf-8")
        parts = text.split("\n")
        in_front, in_code, count = False, False, 0
        for i, line in enumerate(parts):
            if i == 0 and line == "---":
                in_front = True
                continue
            if in_front:
                if line == "---":
                    in_front = False
                continue
            if line.lstrip().startswith("```"):
                in_code = not in_code
            if in_code or line.lstrip().startswith(("<", "import ")):
                continue
            parts[i], n = fix_line(f, line, unknown)
            count += n
        if count:
            total += count
            print(f"{f.relative_to(DOCS)}: {count}")
            if not check:
                f.write_text("\n".join(parts), encoding="utf-8")
    print("合計", total, "（書き換えなし）" if check else "")
    if unknown:
        print("対応表にない名前:", "、".join(sorted(unknown)))


if __name__ == "__main__":
    main()
