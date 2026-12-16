---
title: SRIM で dpa を計算する方法｜式・深さの選び方・化合物の注意
description: SRIM の出力から dpa を計算する式、どの深さの値を報告するか、化合物で注意することがわかります。
status: review
sources:
  - 'Stoller RE et al. Nucl. Instrum. Methods Phys. Res. B 310 (2013) 75–80. doi:10.1016/j.nimb.2013.05.008'
  - 'Nordlund K et al. Nat. Commun. 9 (2018) 1084. doi:10.1038/s41467-018-03415-5'
  - 'Ziegler JF, Biersack JP, Ziegler MD. SRIM – The Stopping and Range of Ions in Matter, SRIM Co. (2008), Ch. 9'
app_keys:
  - dpa
  - depth_range
sidebar:
  label: dpa の計算と解析
  order: 5
---

<div class="rd-summary">

<p class="rd-summary-title">このページの要点</p>

dpa は「空孔の数 × 10⁸ × 照射量 ÷ 原子密度」で出します。

- **深さ**：イオン照射の dpa は深さで大きく変わるので、**どの深さの値か（ピークか、ある範囲の平均か）を必ず書く**。
- **dpa の意味**：比べるための物差しで、照射後に残る欠陥の数ではない。

</div>

## dpa の定義と、SRIM から出す式

dpa（displacements per atom）は、標的の原子 1 個が平均して何回はじき出されたかを表す量です。SRIM の VACANCY.txt から、深さ $x$ での dpa を次の式で出します。

$$
\mathrm{dpa}(x) = \frac{N_\mathrm{vac}(x)\,[\mathrm{vac/(\AA\cdot ion)}] \times 10^{8}\,[\mathrm{\AA/cm}] \times \Phi\,[\mathrm{ions/cm^2}]}{n\,[\mathrm{atoms/cm^3}]}
$$

- $N_\mathrm{vac}(x)$：VACANCY.txt の空孔の数。K-P quick なら「イオンによる空孔」と「反跳原子による空孔」の 2 列の和です（[「出力ファイルの読み方」](../../srim/04-output-files/)のページ）。
- $10^8$：Å を cm に直す係数（1 cm = 10⁸ Å）。これで空孔の数が「cm あたり」になります。
- $\Phi$：照射量（fluence、ions/cm²）。
- $n$：標的の原子密度（atoms/cm³）。VACANCY.txt や TDATA.txt の先頭に「Density = … atoms/cm3」と書かれています。

### 計算例

SRIM Studio の例題（3 MeV の Si イオンを SiC に当てる、K-P quick、10,000 個）で計算します。原子密度は $n = 9.641\times10^{22}$ atoms/cm³（3.21 g/cm³）です。

- 空孔の数が最大になる深さは約 1.46 µm で、そこでの値は $N_\mathrm{vac} \approx 0.350$ vac/(Å·ion) です。
- 照射量を $\Phi = 1\times10^{15}$ ions/cm² とすると、

$$
\mathrm{dpa}_\mathrm{peak} = \frac{0.350 \times 10^{8} \times 10^{15}}{9.641\times10^{22}} \approx 0.36
$$

- 一方、標的（2 µm）全体で平均すると $N_\mathrm{vac} \approx 0.106$ vac/(Å·ion) で、dpa は約 0.11 です。

**同じ照射でも、ピークの値と全体の平均で 3 倍以上違います。** これが次の節の話です。

:::tip[E_d と式の関係]
NRT の式は、損傷エネルギーが $2.5E_d$ 以上のとき $\nu = 0.8\,T_\mathrm{dam}/(2E_d)$ です（$E_d$ 未満なら 0 個、$E_d$ 以上 $2.5E_d$ 未満なら 1 個）。ふつうのイオン照射はこの範囲に入るので、dpa は E_d に反比例します。化合物では元素ごとの E_d の組み合わせで値が決まります。dpa を書くときは、使った E_d も必ず書きます（[「入力」](../../srim/02-input/)のページ）。
:::

## どの深さの値を報告するか

イオンは表面から入って、ある深さで止まります。そのため dpa は深さで大きく変わり、多くの場合、イオンが止まる少し手前でピークになります。上の例でも、空孔のピーク（約 1.46 µm）は、イオンが止まる深さのピーク（約 1.54 µm）より少し浅いところにあります。

報告のしかたは主に次の 3 つです。

| 報告のしかた | 向いている目的 | 注意 |
|---|---|---|
| ピークの値 | 損傷が最も大きいところで起きる現象（非晶質化の始まりなど） | ピークは鋭いことが多く、測る範囲がピークより広いと過大になる |
| ある深さの範囲の平均 | 測定が深さの範囲を持つ場合（押し込み試験、薄膜の X 線回折など） | 範囲（例：0.5〜1.0 µm）を必ず書く |
| 損傷層全体の平均 | 大まかな比較 | 深さの分布の形が違う照射どうしでは比べにくい |

**測定が見ている深さと、dpa を取る深さをそろえる**ことが大事です。たとえばナノインデンテーション（押し込み試験）では、押し込んだ深さより深いところまで変形の影響が及ぶので、その範囲が照射された層の中に収まっているかを確かめます。SRIM Studio にはこの範囲を図の上で確かめる機能があります。

## dpa は欠陥の数ではない

NRT の dpa は比べるための**標準の物差し**です。照射後に試料の中に残っている欠陥の数ではありません（Stoller ら 2013）。

- カスケードの中での再結合：分子動力学の計算では、金属のカスケードで安定に残る欠陥は NRT の dpa の約 3 分の 1 でした（Nordlund ら 2018；鉄の例は Stoller ら 2013）。はじき出された原子の多くが、すぐ近くの空孔に戻るからです。
- 温度と拡散：SRIM は 0 K で、損傷がたまらないと仮定しています（Ziegler ら 2008, Ch. 9）。実際の試料では、欠陥が動いて消えたり集まったりします。
- 原子の混ざり：一方、原子が別の位置に入れ替わる数（原子の混ざり）は、dpa よりずっと大きく、金属では約 30 倍になります（Nordlund ら 2018）。

Nordlund ら（2018）は NRT の dpa を補うものとして、カスケード中の再結合を考慮した **arc-dpa**（athermal recombination corrected dpa）と、原子の混ざりを表す **rpa**（replacements per atom）を提案しています。

:::note[それでも NRT の dpa を使う理由]
NRT の dpa は「正しい欠陥の数」ではなくても、世界中の照射実験で同じ定義が使われているので、比べることができます。中性子照射の dpa もこの定義で計算されています。新しい指標を使う場合も、NRT の dpa を一緒に書いておくと、他の研究と比べられます。
:::

## 損傷速度（dpa/s）と照射時間の決め方

ビームのフラックス（単位時間・単位面積あたりのイオンの数）$\phi$（ions/(cm²·s)）を使えば、損傷速度は次のとおりです。

$$
\dot{\mathrm{dpa}} = \frac{N_\mathrm{vac} \times 10^{8} \times \phi}{n}
$$

目標の dpa に要る照射時間は $t = \mathrm{dpa}_\mathrm{目標} / \dot{\mathrm{dpa}}$ です。フラックスはビームの電流から出します。電流 $I$（A）、ビームの面積 $S$（cm²）、イオンの価数 $q$ のとき、$\phi = I / (q e S)$ です（$e = 1.602\times10^{-19}$ C）。

損傷速度が違うと、同じ dpa でも結果が違うことがあります。欠陥が動いて消える時間が、次の損傷が来るまでの時間と競合するからです。照射の条件として、dpa と一緒に dpa/s と温度も書きます。

## 化合物での注意

- 原子密度：化合物の $n$ は全元素を合わせた原子密度を使います。SRIM の出力の先頭にある値（例：SiC で 9.641 × 10²² atoms/cm³）を使えば間違いません。
- E_d は副格子ごと：化合物では元素ごとに E_d を入れます（例：SiC の Si と C）。どの値をどの文献から取ったかを書きます。
- 元素ごとの空孔：Full cascade では元素ごとの空孔の数が出ますが、空孔の数は多めに出るので（[「計算モード」](../../srim/03-calculation-modes/)のページ）、元素ごとの比を議論するときは注意が要ります。

## 打ち込まれたイオンの濃度

イオンを当てると、損傷と一緒にイオンそのものが試料に入ります。RANGE.txt の値に照射量を掛けると、その濃度が出ます（[「出力ファイルの読み方」](../../srim/04-output-files/)のページ）。

上の例題で $\Phi = 1\times10^{15}$ ions/cm² のとき、注入された Si の濃度のピークは約 $4.3\times10^{19}$ atoms/cm³、つまり原子の約 0.045 at.% です。

注入されたイオンの影響を考えるべきなのは、次のような場合です。

- 照射量が多く、注入元素の濃度が数 at.% 以上になるとき
- 標的にない元素（He・H・希ガス・遷移金属など）を当てるとき。He の泡のように、化学的な影響や気体の析出が起こりうる
- 測定する深さがイオンの止まる深さ（飛程）と重なるとき

自分の元素のイオン（自己イオン、例：SiC に Si や C）を当てるのは、注入元素の化学的な影響を減らすための工夫です。

## 参考文献

- Stoller RE, Toloczko MB, Was GS, Certain AG, Dwaraknath S, Garner FA. On the use of SRIM for computing radiation damage exposure. *Nucl. Instrum. Methods Phys. Res. B* 310 (2013) 75–80. doi:10.1016/j.nimb.2013.05.008
- Nordlund K, Zinkle SJ, Sand AE, et al. Improving atomic displacement and replacement calculations with physically realistic damage models. *Nat. Commun.* 9 (2018) 1084. doi:10.1038/s41467-018-03415-5
- Ziegler JF, Biersack JP, Ziegler MD. *SRIM – The Stopping and Range of Ions in Matter*. SRIM Co. (2008), Ch. 9 TRIM Output Files. ISBN 978-0-9654207-1-6
