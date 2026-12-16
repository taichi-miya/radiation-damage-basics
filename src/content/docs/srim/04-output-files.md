---
title: SRIM の出力ファイルの見方｜VACANCY.txt・RANGE.txt の列と単位
description: VACANCY.txt・RANGE.txt など TRIM の主な出力ファイルの列の意味と単位がわかります。
status: review
banner:
  content: このページは確認中です（Claude が出典と照合済み・著者の確認前）。誤りに気づいたら GitHub の Issue で教えてください。
sources:
  - 'Ziegler JF, Biersack JP, Ziegler MD. SRIM – The Stopping and Range of Ions in Matter, SRIM Co. (2008), Ch. 8–9'
  - 'Stoller RE et al. Nucl. Instrum. Methods Phys. Res. B 310 (2013) 75–80. doi:10.1016/j.nimb.2013.05.008'
app_keys:
  - outputs
  - vacancy
sidebar:
  label: 出力ファイル
  order: 4
---

<div class="rd-summary">

<p class="rd-summary-title">このページの要点</p>

空孔の数を取るときは、VACANCY.txt の**どの列を足すかが計算モードで違います**。

- **K-P quick**：「イオンによる空孔」と「反跳原子による空孔」の 2 列を足す。
- **Full cascade**：元素ごとの列を足し、2 列目の Knock-Ons は足さない。

</div>

## 出力ファイルの一覧

説明書では、出力ファイルは SRIM のフォルダの中の `SRIM Outputs` に書き出されます（Ziegler ら 2008, Ch. 9）。TRIM.exe を自動実行で直接動かしたときは、主な 8 つのファイルが TRIM.exe と同じフォルダに出ることもあります（「インストールと最初の計算」のページ）。深さ方向の分布を表すファイルは、標的（または Viewing Window で指定した深さの範囲）を **100 等分した区間（ビン）** ごとの値が並んでいます。

| ファイル | 中身 | 単位 | 主な使い道 |
|---|---|---|---|
| RANGE.txt | 止まったイオン（と反跳原子）の深さ分布 | (atoms/cm³)/(atoms/cm²) | 注入されたイオンの濃度 |
| VACANCY.txt | 空孔の深さ分布 | vacancies/(Å·ion) | dpa |
| NOVAC.txt | 置換衝突の深さ分布（Full cascade のみ） | 個/(Å·ion) | 同じ元素どうしの置換衝突の数 |
| IONIZ.txt | 電子へ渡ったエネルギーの深さ分布 | eV/(Å·ion) | 電子的な損失、損傷エネルギーの計算 |
| PHONON.txt | 格子振動へ渡ったエネルギーの深さ分布 | eV/(Å·ion)（ファイルの表記は Phonons/(Angstrom-Ion)） | 損傷エネルギーの計算 |
| E2RECOIL.txt | イオンから反跳原子へ渡ったエネルギー | eV/(Å·ion) | 損傷エネルギーの計算 |
| LATERAL.txt | 標的の中でイオンが散乱して横に広がる距離 | Å | マスクの端での注入の広がり（入射ビームの太さではない） |
| BACKSCAT.txt・TRANSMIT.txt | 跳ね返った・突き抜けたイオン | — | 標的の厚さが足りるかの確認 |
| SPUTTER.txt | スパッタされた原子 | — | スパッタリング |
| COLLISON.txt | 衝突ごとの記録 | — | 詳しい解析（大きくなる） |
| TDATA.txt | 計算の条件 | — | 条件の記録 |

## TRIM の結果を読む前に：2 つの前提

TRIM の損傷の結果は次の 2 つの前提の上で計算されています（Ziegler ら 2008, Ch. 9）。

1. **損傷はたまらない。** どのイオンも傷のない完全な標的に入るとして計算します。前のイオンが作った欠陥や、打ち込まれたイオンは、後のイオンに影響しません。
2. **温度は 0 K。** 欠陥の拡散や回復（焼鈍）は起こりません。説明書は、低い照射量のシリコンでは室温で損傷の 99% 以上が回復しうると注意しています。

つまり TRIM の空孔の数は「その場で生まれた数」の見積もりであって、「照射後に残っている欠陥の数」ではありません。

## RANGE.txt：止まったイオンの深さ分布

縦軸の単位は (atoms/cm³)/(atoms/cm²) です。これに照射量 Φ（ions/cm²）を掛けると、注入されたイオンの濃度（atoms/cm³）になります（Ziegler ら 2008, Ch. 9）。

$$
C(x)\,[\mathrm{atoms/cm^3}] = R(x)\,[\mathrm{(atoms/cm^3)/(atoms/cm^2)}] \times \Phi\,[\mathrm{ions/cm^2}]
$$

ファイルの先頭には平均の飛程（projected range）、飛程のばらつき（straggling）などの統計量があります。これらは Viewing Window ではなく、標的全体について計算された値です。

## VACANCY.txt と NOVAC.txt：空孔と置換衝突

VACANCY.txt の単位は vacancies/(Å·ion)、つまりイオン 1 個あたり・深さ 1 Å あたりの空孔の数です。**列の並びは計算モードで違います。**

| 計算モード | 2 列目 | 3 列目以降 | 空孔の総数として足す列 |
|---|---|---|---|
| K-P quick | VACANCIES by IONS（イオンが直接作った空孔） | VACANCIES by RECOILS（反跳原子が作った空孔） | 2 列目 ＋ 3 列目 |
| Full cascade | （イオン名）Knock-Ons | 標的の元素ごとの Vacancies | 3 列目以降の和（Knock-Ons は足さない） |

Full cascade で Knock-Ons を足さないのは、元素ごとの列に、イオンが直接作った空孔も反跳原子が作った空孔もすでに含まれているからです（Ziegler ら 2008, Ch. 9）。Knock-Ons も足すと、イオンが直接作った分を二重に数えます。

**置換衝突**（replacement collision）は、動いている原子が同じ元素の原子をはじき出し、自分はその場所に収まる衝突です。標的は見かけ上変わらないので、空孔には数えません。次の関係があります（Ziegler ら 2008, Ch. 8）。

$$
\text{はじき出し（displacements）} = \text{空孔（vacancies）} + \text{置換衝突（replacement collisions）}
$$

置換衝突は珍しくありません。説明書の例（B イオンを W／SiO₂／Si の 3 層に当てた計算）では、はじき出しの約 13% が置換衝突でした（Ziegler ら 2008, Ch. 9）。NOVAC.txt には、この置換衝突の深さ分布が入っています。**K-P quick では置換衝突は計算されません。** K-P quick の NOVAC.txt には「There are NO Replacement Collisions calculated.」とだけ書かれます。

:::caution[Full cascade の空孔数は多めに出る]
Full cascade の VACANCY.txt の空孔数は、K-P quick より多く出ます。鉄やニッケルの計算では約 2 倍でした（Stoller ら 2013）。この本の SRIM Studio の例題（3 MeV の Si イオンを SiC に当てた計算）では、イオン 1 個あたりの空孔の総数が K-P quick で 2118 個、Full cascade で 2701 個（約 1.3 倍）でした。比は条件によって変わります。dpa を比べる目的なら K-P quick を使います（「計算モード」のページ）。
:::

## IONIZ.txt・PHONON.txt・E2RECOIL.txt：エネルギーの行き先

イオンのエネルギーは最終的に、電子の励起（ionization）と格子振動（phonons）などに分かれます（Ziegler ら 2008, Ch. 9）。

- IONIZ.txt：電子へ渡ったエネルギー。イオンが渡した分と、反跳原子が渡した分の列があります。
- PHONON.txt：格子振動へ渡ったエネルギー。説明書の例では、フォノンの 90% 以上が反跳原子によるものでした。
- E2RECOIL.txt：イオンから反跳原子へ渡ったエネルギーと、標的の原子が吸収したエネルギー。

これらのファイルから損傷エネルギー $T_\mathrm{dam}$（原子の衝突に使われたエネルギー）を求め、NRT の式で dpa を出すこともできます。Stoller ら（2013）は、K-P quick で計算する場合でも、VACANCY.txt の空孔数よりこの方法を勧めています。ただし、損傷エネルギーを出すエネルギーの内訳の式には 2019 年に訂正が出ています。イオンが格子振動に渡したエネルギーを二重に数えていた点と、標的を突き抜けたイオンのエネルギーを差し引く必要がある点です（Stoller ら 2019）。この方法で計算するときは、訂正後の論文に従ってください。

## TDATA.txt と計算条件の記録

TDATA.txt にはイオン・標的・E_d などの計算の条件が書かれています。他のファイルの先頭にも「See file: SRIM Outputs\TDATA.txt」とあり、条件はここにまとまっています。

論文の Methods には少なくとも次を書きます。

- SRIM のバージョン（例：SRIM-2013）
- 計算モード（K-P quick か Full cascade か）
- イオンの元素・エネルギー・入射角、計算したイオンの数
- 標的の組成・密度・厚さ
- 元素ごとの E_d（と出典）、E_latt、E_surf
- dpa をどのファイルのどの列から、どう計算したか

## ファイルを読むときの注意

数値は `200010.E-03` のように、仮数部の小数点の位置がそろっていない書き方で並んでいます。`200010.E-03` は 200.010 です。表計算ソフトや Python で読むときは、指数表記として数値に直してから使ってください。SRIM Studio を使えば、この変換と列の選び方は自動で行われます。

## 参考文献

- Ziegler JF, Biersack JP, Ziegler MD. *SRIM – The Stopping and Range of Ions in Matter*. SRIM Co. (2008), Ch. 8 TRIM – Setup and Input, Ch. 9 TRIM Output Files.
- Stoller RE, Toloczko MB, Was GS, Certain AG, Dwaraknath S, Garner FA. On the use of SRIM for computing radiation damage exposure. *Nucl. Instrum. Methods Phys. Res. B* 310 (2013) 75–80. doi:10.1016/j.nimb.2013.05.008
- Stoller RE et al. Erratum. *Nucl. Instrum. Methods Phys. Res. B* 459 (2019) 196–197. doi:10.1016/j.nimb.2019.08.015
