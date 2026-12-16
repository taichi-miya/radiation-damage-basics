---
title: SRIM の Quick calculation と Full cascade の違い｜dpa 計算ではどちらを選ぶか
description: TRIM の計算モード（K-P quick と Full cascade）の違いと、dpa を出す目的でどちらを選ぶべきかがわかります。
status: review
banner:
  content: このページは確認中です（Claude が出典と照合済み・著者の確認前）。誤りに気づいたら GitHub の Issue で教えてください。
sources:
  - 'Ziegler JF, Biersack JP, Ziegler MD. SRIM – The Stopping and Range of Ions in Matter, SRIM Co. (2008), Ch. 8 TRIM – Setup and Input'
  - 'Stoller RE et al. Nucl. Instrum. Methods Phys. Res. B 310 (2013) 75–80. doi:10.1016/j.nimb.2013.05.008'
  - 'Stoller RE et al. Erratum. Nucl. Instrum. Methods Phys. Res. B 459 (2019) 196–197. doi:10.1016/j.nimb.2019.08.015'
  - 'Kinchin GH, Pease RS. Rep. Prog. Phys. 18 (1955) 1–51. doi:10.1088/0034-4885/18/1/301'
  - 'Norgett MJ, Robinson MT, Torrens IM. Nucl. Eng. Des. 33 (1975) 50–54. doi:10.1016/0029-5493(75)90035-7'
app_keys:
  - calc_mode
sidebar:
  label: 計算モード
  order: 3
---

<div class="rd-summary">

<p class="rd-summary-title">このページの要点</p>

dpa を出して他の実験（とくに中性子照射）と比べたいなら、**K-P quick** を選びます。

- **Full cascade の問題**：計算が重いうえに、出力ファイル VACANCY.txt の空孔数が K-P quick より多く出て（鉄では約 2 倍）、dpa の値としては信頼できない（Stoller ら 2013）。

</div>

## 計算モードの一覧

TRIM の設定画面（TRIM Setup）の右上で、計算の種類（Type of TRIM Calculation）を選びます。主な選択肢は次のとおりです（Ziegler ら 2008, Ch. 8）。

| 画面の表記 | この本での呼び方 | 何を追うか | 主な用途 |
|---|---|---|---|
| Ion Distribution and Quick Calculation of Damage | K-P quick | イオンだけを追い、反跳原子が作る損傷は式で見積もる | 飛程、dpa |
| Detailed Calculation with Full Damage Cascades | Full cascade | 反跳原子も 1 個ずつ、エネルギーがはじき出しエネルギー以下になるまで追う | 反跳原子の詳細、置換衝突 |
| Monolayer Collision Steps | — | すべての単原子層で必ず衝突させる | 全衝突の記録（COLLISON.txt） |
| Calculation of Surface Sputtering | — | 同上。スパッタリング用の図が付く | スパッタリング |
| Neutron / Electron / Photon Cascades | — | 外部で作った反跳原子の一覧（TRIM.DAT）から損傷だけを計算 | 中性子などの損傷 |

イオンの止まる深さ（飛程）、イオンから電子へ渡るエネルギー、反跳原子へ渡るエネルギーは、K-P quick でも Full cascade でも同じ結果になります。TRIM はイオンと反跳原子で別々の乱数を使うからです（Ziegler ら 2008, Ch. 8）。違いが出るのは、**反跳原子の扱い**です。K-P quick は反跳原子を追わず、反跳原子が電子へ失うエネルギーと損傷の数を式で見積もります。そのため、損傷の数のほか、反跳原子の移動（層どうしの混ざりやスパッタリング）も Full cascade とは違ってきます。

## K-P quick の仕組み

K-P quick は、イオンが標的の原子をはじいたところまでは 1 回ずつ計算し、はじかれた原子（一次はじき出し原子、primary knock-on atom, PKA）がその先に何個の原子をはじき出すかを、式で見積もります。式は Kinchin と Pease（1955）の考え方を、のちに Sigmund や Norgett・Robinson・Torrens（NRT）が修正したものです（Ziegler ら 2008, Ch. 8）。

NRT の式は PKA 1 個が作るはじき出し（フレンケル対、Frenkel pair）の数 $\nu_\mathrm{NRT}$ を、損傷エネルギーの範囲ごとに次のように決めます（Norgett ら 1975）。

$$
\nu_\mathrm{NRT} = \begin{cases} 0 & (T_\mathrm{dam} < E_d) \\ 1 & (E_d \le T_\mathrm{dam} < 2.5\,E_d) \\ \dfrac{0.8\,T_\mathrm{dam}}{2E_d} & (T_\mathrm{dam} \ge 2.5\,E_d) \end{cases}
$$

ここで $T_\mathrm{dam}$ は損傷エネルギー（damage energy）、つまり PKA のエネルギーのうち、電子の励起ではなく原子どうしの弾性衝突に使われた分です。$E_d$ ははじき出しエネルギー（displacement threshold energy）です。分母の 2 はエネルギー $2E_d$ ごとに 1 個はじき出せるという Kinchin–Pease の考え方から来ています。係数 0.8 は実際の原子間の力では衝突が理想的な剛体球の衝突より効率が悪いことを補正する値です。

NRT の式は、照射損傷の分野で**国際的な標準の dpa の定義**として使われています（Stoller ら 2013）。中性子照射の dpa も、ふつうはこの式で計算されています。

## Full cascade の仕組み

Full cascade は反跳原子を 1 個ずつ追いかけ、そのエネルギーが標的の中で一番低いはじき出しエネルギーを下回るまで計算を続けます（Ziegler ら 2008, Ch. 8）。

- 置換衝突（replacement collision、はじかれた原子の跡に同じ種類の原子が入る衝突）の数や、元素ごとの反跳原子の情報が得られます。
- 反跳原子をすべて追うので、計算は K-P quick よりずっと重くなります。重いイオンを高いエネルギーで当てる条件では、とくに時間がかかります。

名前から「Full cascade のほうが正確」と思いがちで、SRIM の説明書もかつては Full cascade を勧めていました。しかし dpa については次に述べるとおり、そうではありません（Stoller ら 2013）。

## どちらを選ぶか

Stoller ら（2013）は鉄に Fe イオン・陽子を当てる条件などで、2 つのモードを比べました。結果は次のとおりです。

- **損傷エネルギー $T_\mathrm{dam}$ は、2 つのモードでほぼ同じ**でした（違いは 1.05〜1.10 倍）。
- ところが **VACANCY.txt の空孔数は、Full cascade が K-P quick の約 2 倍**（2.06〜2.43 倍）でした。比は条件で変わり、この本の SiC の例題では約 1.3 倍でした（「出力ファイルの読み方」のページ）。
- 同じ損傷エネルギーからは同じ数のはじき出しが生じるはずなので、Full cascade の VACANCY.txt の空孔数は dpa の指標として信頼できない、と結論しています。69 keV の Fe イオンの例では、電子への損失がなく、イオンのエネルギーが全部損傷エネルギーになったとしても、NRT の式（$E_d$ = 40 eV）では最大 690 個にしかならないのに、Full cascade の VACANCY.txt からは約 950 個が出ていました。

そのうえで Stoller ら（2013）は dpa を中性子照射や他のイオン照射と比べるなら、次の手順を勧めています。

1. K-P quick で計算する。
2. はじき出しエネルギーには推奨値を使う（鉄・鉄合金なら 40 eV）。
3. 格子結合エネルギー（lattice binding energy, E_latt）を 0 にする。
4. 損傷エネルギー $T_\mathrm{dam}$ を出力から求め、NRT の式ではじき出しの数を出す。

手順 4 で $T_\mathrm{dam}$ を出力から求める式については、2019 年に訂正（Erratum）が出ています。原論文の式では、イオンが格子振動（フォノン）に渡したエネルギーが二重に数えられていました（Stoller ら 2019）。損傷エネルギーから dpa を出す場合は、訂正後の論文を参照してください。

| 目的 | 選ぶモード | 理由 |
|---|---|---|
| dpa を出し、他の照射実験と比べる | K-P quick | NRT の標準の dpa と整合する（Stoller ら 2013） |
| イオンの飛程・注入量の分布だけ知りたい | K-P quick | 飛程はどちらでも同じ結果で、K-P quick のほうが速い |
| 置換衝突や、元素ごとの反跳原子の詳細を見たい | Full cascade | K-P quick では得られない |
| スパッタリングを計算する | Surface Sputtering（または Full cascade） | 反跳原子を追う必要がある。Surface Sputtering は表面の単原子層ごとに衝突させるので、より正確 |

:::caution[よくある誤り]
Full cascade で計算し、VACANCY.txt の空孔数をそのまま dpa に換算すると、dpa を多めに見積もります（鉄では約 2 倍）。他の論文の dpa と比べるときは、相手がどのモードで、どの出力から dpa を出したかを確かめてください。
:::

:::note[dpa は「本当の欠陥の数」ではない]
NRT の dpa は、比べるための**標準の物差し**であって、照射後に残る欠陥の数ではありません。分子動力学の計算では、安定に残るはじき出しは NRT の値の約 3 分の 1 でした（鉄、損傷エネルギー 50 keV の例。Stoller ら 2013）。詳しくは「解析の実務」のページで扱います。
:::

:::tip[論文に書くこと]
SRIM のバージョン、計算モード（K-P quick か Full cascade か）、各元素のはじき出しエネルギーとその出典、格子結合エネルギーの値、dpa をどの出力からどう計算したか。これがそろっていれば、読者があなたの dpa を他の実験と比べられます。
:::

## 参考文献

- Ziegler JF, Biersack JP, Ziegler MD. *SRIM – The Stopping and Range of Ions in Matter*. SRIM Co. (2008), Ch. 8 TRIM – Setup and Input.
- Stoller RE, Toloczko MB, Was GS, Certain AG, Dwaraknath S, Garner FA. On the use of SRIM for computing radiation damage exposure. *Nucl. Instrum. Methods Phys. Res. B* 310 (2013) 75–80. doi:10.1016/j.nimb.2013.05.008
- Stoller RE et al. Erratum to "On the use of SRIM for computing radiation damage exposure". *Nucl. Instrum. Methods Phys. Res. B* 459 (2019) 196–197. doi:10.1016/j.nimb.2019.08.015
- Kinchin GH, Pease RS. The displacement of atoms in solids by radiation. *Rep. Prog. Phys.* 18 (1955) 1–51. doi:10.1088/0034-4885/18/1/301
- Norgett MJ, Robinson MT, Torrens IM. A proposed method of calculating displacement dose rates. *Nucl. Eng. Des.* 33 (1975) 50–54. doi:10.1016/0029-5493(75)90035-7
