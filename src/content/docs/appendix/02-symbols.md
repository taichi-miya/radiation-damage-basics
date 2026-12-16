---
title: 記号表｜この本で使う主な記号
description: この本で使う主な記号（はじき出しエネルギー、阻止能、飛程、dpa、点欠陥の濃度、非晶質化の臨界量、照射誘起の粘性、機械特性の記号など）の意味と単位を、その記号を説明しているページへのリンクとともにまとめます。
status: review
sources:
  - 'この本の各ページの記述をまとめたもの'
sidebar:
  label: 記号表
  order: 2
---

この本で使う主な記号を、分野ごとにまとめました。同じ文字でもページによって別の意味に使うことがあるので、迷ったときは、それぞれの記号を説明しているページで確かめてください。

## はじき出しとカスケード

| 記号 | 意味 | 単位の例 | 説明しているページ |
|---|---|---|---|
| $E_d$ | はじき出しエネルギー。原子を元の位置からはじき出すのに要る最小のエネルギー | eV | [「放射線と物質の相互作用」](../../basics/01-interaction/)、[「E_d の表」](../03-ed-table/) |
| $T$ | 衝突で原子が受け取るエネルギー（ページによっては温度） | eV | [「放射線と物質の相互作用」](../../basics/01-interaction/) |
| $T_\mathrm{dam}$ | 損傷エネルギー。PKA のエネルギーのうち、原子の衝突に使われる分 | eV | [「はじき出しとカスケード」](../../basics/03-displacement-cascade/) |
| $E_c$ | これより大きいエネルギーの PKA は、電子の励起だけでエネルギーを失うとする目安のエネルギー | eV | [「はじき出しとカスケード」](../../basics/03-displacement-cascade/) |
| $\nu_\mathrm{NRT}$ | NRT の式で求めた、はじき出された原子の数 | 個 | [「はじき出しとカスケード」](../../basics/03-displacement-cascade/) |
| $\xi$、$b_\mathrm{arc}$、$c_\mathrm{arc}$ | arc-dpa で、生き残る欠陥の割合を表す関数と、その係数 | — | [「はじき出しとカスケード」](../../basics/03-displacement-cascade/) |
| dpa | 1 個の原子が平均で何回はじき出されたかを表す照射量 | dpa | [「照射の場と条件」](../../basics/07-irradiation-conditions/)、[「解析の実務」](../../srim/05-analysis/) |

## 阻止能と飛程

| 記号 | 意味 | 単位の例 | 説明しているページ |
|---|---|---|---|
| $-dE/dx$、$S(E)$ | 阻止能。荷電粒子が進む距離あたりに失うエネルギー | keV/nm、eV/(10¹⁵ atoms/cm²) | [「阻止能」](../../basics/02-stopping-power/) |
| $S_n$ | 核的阻止能。原子核との衝突で失う分 | keV/nm | [「阻止能」](../../basics/02-stopping-power/) |
| $S_e$ | 電子的阻止能。電子の励起で失う分 | keV/nm | [「阻止能」](../../basics/02-stopping-power/) |
| $S_{et}$ | イオントラックができ始める電子的阻止能のしきい値 | keV/nm | [「電子励起効果とイオントラック」](../../ceramics/phenomena/04-electronic-excitation/) |
| $R_p$ | 射影飛程。イオンが止まる深さの平均 | nm、µm | [「阻止能」](../../basics/02-stopping-power/) |
| $\Delta R_p$ | 射影飛程のばらつき（標準偏差） | nm、µm | [「阻止能」](../../basics/02-stopping-power/) |
| $\Phi$ | 照射量（フルエンス）。単位面積あたりに当たった粒子の数 | ions/cm²、n/cm² | [「電流と照射量の測り方」](../../experiments/practice/01-beam-current-fluence/) |
| $\phi$ | 照射の速さ（フラックス）。単位面積・単位時間あたりの粒子の数。dpa/s を表すときは $\dot\phi$ と書いたページもある | ions/(cm²·s)、dpa/s | [「電流と照射量の測り方」](../../experiments/practice/01-beam-current-fluence/) |

## 点欠陥と拡散

| 記号 | 意味 | 単位の例 | 説明しているページ |
|---|---|---|---|
| $C_v$、$C_i$ | 空孔と格子間原子の濃度 | 原子の数に対する割合 | [「点欠陥・拡散・反応速度論」](../../basics/04-point-defects-kinetics/) |
| $K_0$ | 点欠陥がつくられる速さ | dpa/s | [「点欠陥・拡散・反応速度論」](../../basics/04-point-defects-kinetics/) |
| $k^2$ | シンク強度。欠陥を吸い込む場所（転位、粒界など）の強さ | m⁻² | [「点欠陥・拡散・反応速度論」](../../basics/04-point-defects-kinetics/) |
| $D$、$D_0$ | 拡散係数と、その前の係数 | m²/s | [「点欠陥・拡散・反応速度論」](../../basics/04-point-defects-kinetics/) |
| $D_\mathrm{rad}$ | 照射で速くなった拡散係数 | m²/s | [「点欠陥・拡散・反応速度論」](../../basics/04-point-defects-kinetics/) |
| $E_m^v$ | 空孔が動くのに要るエネルギー（移動エネルギー） | eV | [「照射の場と条件」](../../basics/07-irradiation-conditions/) |
| $T_m$ | 融点。$T/T_m$ で温度の高さを表す | K | [「点欠陥・拡散・反応速度論」](../../basics/04-point-defects-kinetics/) |

## セラミックスの照射効果

| 記号 | 意味 | 単位の例 | 説明しているページ |
|---|---|---|---|
| $D_c$ | 臨界非晶質化線量。完全に非晶質になる照射量 | dpa、ions/cm² | [「非晶質化」](../../ceramics/phenomena/01-amorphization/) |
| $T_c$ | 臨界温度。これより高い温度では非晶質にならない | K | [「非晶質化」](../../ceramics/phenomena/01-amorphization/) |
| $T_g$ | ガラス転移温度 | K | [「非晶質化」](../../ceramics/phenomena/01-amorphization/) |
| $\eta_\mathrm{rad}$ | 照射誘起の粘性 | Pa·ion/cm² | [「照射誘起流動・クリープ」](../../ceramics/phenomena/03-radiation-induced-flow/) |
| $H$、$H_\infty$ | イオン照射でできた段差の高さと、その飽和した値 | nm | [「照射誘起膨張」](../../ceramics/phenomena/02-swelling/) |
| $i$ | スピネルの反転度。A の席に入った B の陽イオンの割合 | — | [「MgAl₂O₄」](../../ceramics/materials/03-mgal2o4/) |
| $C$、$C_\infty$、$\Phi_S$ | シリカガラスの体積の縮み、その飽和した値、飽和に要する照射量の目安 | %、n/cm² | [「SiO₂」](../../ceramics/materials/05-sio2/) |

## 機械特性

| 記号 | 意味 | 単位の例 | 説明しているページ |
|---|---|---|---|
| $\Delta\sigma_y$ | 照射による降伏応力の増え | MPa | [「特性の変化」](../../basics/06-property-changes/) |
| $\Delta T_{41}$ | シャルピー試験で、吸収エネルギーが 41 J になる温度のずれ（DBTT の上昇の目安） | °C | [「特性の変化」](../../basics/06-property-changes/)、[「照射材の機械試験」](../../experiments/testing/01-mechanical-tests/) |
| $K_{Ic}$ | 破壊靱性 | MPa·m¹ᐟ² | [「照射材の機械試験」](../../experiments/testing/01-mechanical-tests/) |
| $T_0$ | マスターカーブ法の基準温度。厚さ 1 インチ（25.4 mm）の試験片で破壊靱性の中央値が 100 MPa·m¹ᐟ² になる温度 | °C | [「照射材の機械試験」](../../experiments/testing/01-mechanical-tests/) |
| $H_0$ | 押し込みが十分に深いときの硬さ（Nix–Gao の式） | GPa | [「微小試験」](../../experiments/testing/02-micro-tests/) |
