---
title: E_d の表｜はじき出しエネルギーの値
description: dpa の計算や SRIM の入力に使うはじき出しエネルギー E_d の値を、金属（ASTM E521 の推奨値）とセラミックス（Zinkle・Kinoshita 1997 の推奨値と、その後の報告）に分けてまとめ、使うときの注意を説明します。
status: review
sources:
  - 'Was GS. Fundamentals of Radiation Materials Science: Metals and Alloys. Springer (2007). ISBN 978-3-540-49471-3'
  - 'Zinkle SJ, Kinoshita C. Defect production in ceramics. J. Nucl. Mater. 251 (1997) 200–217. doi:10.1016/S0022-3115(97)00224-9'
  - 'Costantini J-M, Beuneu F. Threshold displacement energy in yttria-stabilized zirconia. Phys. Status Solidi C 4 (2007) 1258–1263. doi:10.1002/pssc.200673752'
sidebar:
  label: E_d の表
  order: 3
---

<div class="rd-summary">

<p class="rd-summary-title">このページの要点</p>

はじき出しエネルギー $E_d$ は dpa の計算や SRIM の入力に使う値です。どの値を使ったかで dpa は大きく変わるので、論文や報告には使った値を必ず書きます。

- **金属**：ASTM E521 の推奨値を使うのがふつう。Fe、Ni、Cr などの遷移金属は 40 eV。
- **セラミックス**：副格子ごとに値が違う。Zinkle・Kinoshita（1997）の推奨値がよく使われるが、精度は ±5〜10 eV ほどで、値のない材料も多い。
- **向き**：表の値は結晶のはじき出しやすい向きで平均したもの。あらゆる向きにはじかれる中性子照射では、もっと大きな値が要る可能性がある。

</div>

$E_d$ の意味は[「放射線と物質の相互作用」](../../basics/01-interaction/)と[「はじき出しとカスケード」](../../basics/03-displacement-cascade/)のページで、SRIM での入れ方は[「入力」](../../srim/02-input/)のページで扱います。

## 金属

金属の $E_d$ には ASTM E521 の推奨値がよく使われます。$E_{d,\min}$ は、いちばんはじき出しやすい向きの値です。$E_d$ は dpa の計算に使うよう推奨された実効的な値です（Was 2007, Table 2.2）。

| 金属 | 結晶 | $E_{d,\min}$ [eV] | $E_d$ [eV] |
|---|---|---|---|
| Al | fcc | 16 | 25 |
| Ti | hcp | 19 | 30 |
| V | bcc | — | 40 |
| Cr | bcc | 28 | 40 |
| Mn | bcc | — | 40 |
| Fe | bcc | 20 | 40 |
| Co | fcc | 22 | 40 |
| Ni | fcc | 23 | 40 |
| Cu | fcc | 19 | 30 |
| Zr | hcp | 21 | 40 |
| Nb | bcc | 36 | 60 |
| Mo | bcc | 33 | 60 |
| Ta | bcc | 34 | 90 |
| W | bcc | 40 | 90 |
| Pb | fcc | 14 | 25 |
| ステンレス鋼 | fcc | — | 40 |

（Was 2007, Table 2.2。元の出典は ASTM E521 (1996)）

遷移金属には 40 eV がよく使われます（Was 2007）。鉄や鉄の合金を SRIM で計算して中性子照射と比べるときも、40 eV が推奨されています（[「入力」](../../srim/02-input/)のページ）。

## セラミックス

セラミックスでは、原子の種類ごと（副格子ごと）に $E_d$ が違います。Zinkle と Kinoshita（1997）は、それまでの測定を見直して、次の値を推奨しています。

| 材料 | 陽イオン側（または Si）[eV] | 陰イオン側（または C）[eV] | 注記 |
|---|---|---|---|
| Al₂O₃ | Al：約 20 | O：50 | O の以前の標準値は 76 eV |
| MgO | Mg：55 | O：55 | 5 つの研究がよく一致 |
| MgAl₂O₄ | （記載なし） | O：60 | 測定は 1 例だけ |
| ZnO | Zn：約 50 | O：55 | Zn の値はやや不確か |
| BeO | Be：約 25 | O：約 70（？） | ばらつきが大きい |
| UO₂ | U：40 | O：20 | 測定は 1 例だけ |
| SiC | Si：約 40（？） | C：20 | Si の値は不確か |
| 黒鉛 | C：30 | — | データが多い |
| ダイヤモンド | C：40 | — | 測定は 4 例 |

（Zinkle と Kinoshita 1997, Table 3）

その後に報告された値や、各ページで紹介した値には、次のようなものがあります。

| 材料 | 値 [eV] | 出典と注記 |
|---|---|---|
| SiC | C：21.8 | 6H 型の SiC への電子線の実験（[「はじき出しとカスケード」](../../basics/03-displacement-cascade/)のページ） |
| ZrO₂（YSZ） | O なら約 120、Zr（や Y）なら約 80 | 電子線で F⁺ 中心ができ始めるエネルギーから見積もった、2 通りの解釈。よく使われる 40 eV には根拠がないとしている（Costantini・Beuneu 2007。[「ZrO₂・YSZ」](../../ceramics/materials/04-zro2-ysz/)のページ） |

窒化物（AlN、Si₃N₄ など）、ZrO₂、Y₂O₃ などは 1997 年の時点で実験や計算で求めた値がないとされていました（Zinkle と Kinoshita 1997）。

## 使うときの注意

- **向きの平均**：セラミックスの表の値は、はじき出しやすい低い指数の向きで平均した値です。中性子照射のように原子があらゆる向きにはじかれるときは、すべての向きで平均した値が要り、それは表の値より 30% ほど大きいと推測されています（Zinkle と Kinoshita 1997）。
- **精度**：おおむね ±5〜10 eV です（Zinkle と Kinoshita 1997）。
- **研究ごとの違い**：同じ材料でも、研究によって使った $E_d$ が違います。たとえば Al₂O₃ では、Al 20 eV と O 50 eV を使った研究も、SRIM の初期値（Al 25 eV、O 28 eV）を使った研究もあります。dpa の数字を比べるときは、どの $E_d$ と、どの計算のしかたで求めた値かを確かめます（[「Al₂O₃」](../../ceramics/materials/02-al2o3/)のページ、[「非晶質化」](../../ceramics/phenomena/01-amorphization/)のページ）。
- **書き方**：論文や報告では、使った $E_d$ を元素ごとに書き、SRIM の計算モード（Quick か Full か）も添えます（[「計算モード」](../../srim/03-calculation-modes/)のページ）。

## 参考文献

- Costantini J-M, Beuneu F. Threshold displacement energy in yttria-stabilized zirconia. *Phys. Status Solidi C* 4 (2007) 1258–1263. doi:10.1002/pssc.200673752
- Was GS. *Fundamentals of Radiation Materials Science: Metals and Alloys*. Springer (2007). ISBN 978-3-540-49471-3
- Zinkle SJ, Kinoshita C. Defect production in ceramics. *J. Nucl. Mater.* 251 (1997) 200–217. doi:10.1016/S0022-3115(97)00224-9
