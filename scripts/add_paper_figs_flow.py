"""照射誘起流動のページに、CC BY の論文の図（Aramesh 2018 Fig. 3、Amekura 2023 Fig. 1）を入れる。何度実行しても同じ結果になる。"""
from pathlib import Path

p = Path(__file__).resolve().parent.parent / "src/content/docs/ceramics/phenomena/03-radiation-induced-flow.mdx"
t = p.read_text(encoding="utf-8")
if "aramesh2018_fig3.png" in t:
    raise SystemExit("already")

imp = "import ColloidHammering from '../../../../components/figures/ColloidHammering.astro';"
t = t.replace(imp, imp + "\nimport PaperFigure from '../../../../components/figures/PaperFigure.astro';", 1)

a = "（Mayer ら 1994）。\n\n## 研究の意義と未解決の問題"
assert t.count(a) == 1
t = t.replace(a, """（Mayer ら 1994）。
- **穴の形**：細かい穴の並んだ膜に照射し、穴がふさがっていく様子を断面の TEM で見る。Aramesh ら（2018）は、陽極酸化でつくった非晶質のアルミナの膜に 25 keV の He イオンを少しずつ当てると、まわりの物質が流れ込んで穴がふさがることを示しました。熱処理で結晶にした膜では、穴はふさがりませんでした。

<PaperFigure src="aramesh2018_fig3.png" alt="He イオンの照射で非晶質アルミナの穴がふさがっていく断面の TEM 像" caption="Si 基板の上の非晶質アルミナ（AAO）の膜に、25 keV の He イオンをゆっくり当てたときの断面の TEM 像。照射量は a から e の順に 0、約 5×10¹⁴、約 2×10¹⁵、約 3×10¹⁵、約 2×10¹⁶ ions/cm²。赤い矢印は物質の流れの向き。穴の上と下から物質が流れ込み、最後は穴がなくなる。黄色の線は 50 nm。" source="Aramesh M, Mayamei Y, Wolff A, Ostrikov K. Nat. Commun. 9 (2018) 835, Fig. 3a–e. doi:10.1038/s41467-018-03316-7" />

## 研究の意義と未解決の問題""")

a = "シリカ自体のイオンハンマリングを否定するものではありませんが"
assert t.count(a) == 1
t = t.replace(a, """<PaperFigure src="amekura2023_fig1.png" alt="シリカ中の V ナノ粒子の断面の TEM 像。照射の前は丸く、照射の後はビームの向きに伸びている" caption="シリカの中の V のナノ粒子の断面の TEM 像。(a)(b) は照射の前、(c)(d) は 300 K、(e) は 591 K で 120 MeV の Ag イオンを 1×10¹⁴ ions/cm² 当てた後。(b)(d) は照射の前に 591 K で 5 時間の熱処理をしたもの。照射の後は、粒子がイオンの入射の向きに細長く伸びている。591 K でも 300 K と同じかそれ以上に伸びている。" source="Amekura H, Khan SA, Kulriya PK, Kabiraj D. Quantum Beam Sci. 7 (2023) 12, Fig. 1. doi:10.3390/qubs7020012" changes="図をそのまま掲載" />

""" + a, 1)

src_line = "  - 'Amekura H, Khan SA"
t = t.replace(src_line, "  - 'Aramesh M, Mayamei Y, Wolff A, Ostrikov K. Superplastic nanoscale pore shaping by ion irradiation. Nat. Commun. 9 (2018) 835. doi:10.1038/s41467-018-03316-7'\n" + src_line, 1)
ref = "- Benyagoub A, Löffler S"
t = t.replace(ref, "- Aramesh M, Mayamei Y, Wolff A, Ostrikov K. Superplastic nanoscale pore shaping by ion irradiation. *Nat. Commun.* 9 (2018) 835. doi:10.1038/s41467-018-03316-7\n" + ref, 1)
p.write_bytes(t.encode("utf-8"))
print("ok")
