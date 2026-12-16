---
title: SRIM を高速化する方法｜SRIM Studio で並列計算・日本語 GUI
description: SRIM（TRIM）の計算を並列で速く回す方法と、日本語で使える GUI「SRIM Studio」の使い方がわかります。
status: review
sources:
  - 'Ziegler JF, Biersack JP, Ziegler MD. SRIM – The Stopping and Range of Ions in Matter, SRIM Co. (2008), Ch. 7–9'
  - 'Vaidyanathan VS et al. Nucl. Instrum. Methods Phys. Res. B 552 (2024) 165372. doi:10.1016/j.nimb.2024.165372'
  - 'Miyagishi T. SRIM Studio (2026), https://github.com/taichi-miya/srim-studio （README）'
sidebar:
  label: 高速化と SRIM Studio
  order: 6
---

<div class="rd-summary">

<p class="rd-summary-title">このページの要点</p>

TRIM の計算を速くする基本は、次の 2 つです。

1. 計算中の図の表示や細かい出力を切る。
2. 1 つの計算を「乱数の種の違う何本かの TRIM」に分けて同時に走らせ、結果をイオン数で重み付けして平均する。

- **種を変える**：種を変えずに分けても、同じ計算を繰り返すだけで統計は増えない。
- **道具**：分割と合算を自動で行う道具の 1 つとして、この本の著者が作った非公式の GUI「SRIM Studio」がある。

</div>

## なぜ TRIM は遅いのか

TRIM はイオンを 1 個ずつモンテカルロ法で追います。とくに Full cascade では反跳原子まですべて追うので、重いイオンを高いエネルギーで当てると、1 個のイオンの計算に時間がかかります（[「計算モード」](../../srim/03-calculation-modes/)のページ）。統計のゆらぎを小さくするには多くのイオンが要るので、計算は長くなりがちです。

さらに TRIM は計算しながらイオンの軌跡の図を描きます。説明書は、計算中に図の表示や、衝突ごとの記録のような逐次の出力を有効にしたままにすると、計算がかなり遅くなると注意しています（Ziegler ら 2008, Ch. 9）。

## 1 本の TRIM を速くする

まず、1 本の TRIM の中でできることです。

- 図の表示を減らす。計算の途中で開いている図はイオンごとに描き直されます。
- 要らない逐次の出力を切る。衝突ごとの記録（COLLISON.txt）などは、必要なときだけ有効にします（Ziegler ら 2008, Ch. 9）。
- 計算モードを選ぶ。dpa を出すだけなら、反跳原子を追わない K-P quick で足ります（[「計算モード」](../../srim/03-calculation-modes/)のページ）。

## 並列化の考え方：乱数の種を変えて分ける

TRIM は、入力が同じなら、何度計算しても同じ結果を出します。乱数の種の既定値が決まっているからです（Ziegler ら 2008, Ch. 7, 8）。そこで、並列に計算するときは次のようにします。

1. 1 つの計算（例：30,000 イオン）を $k$ 個のかたまり（チャンク）に分ける。
2. チャンクごとに**違う乱数の種**を入れて、別々のフォルダで TRIM を同時に走らせる。
3. 深さ分布（VACANCY・RANGE・IONIZ など）は「イオン 1 個あたり」の値なので、**イオン数で重み付けして平均**する。平均の飛程とそのばらつきは各チャンクの 1 次・2 次のモーメントから合成する。

同じ考え方は、Vaidyanathan ら（2024）も調べています。Si に入れた低いエネルギーの Ga イオン（集束イオンビームの条件）と 36 MeV の C イオンを K-P quick で計算し、イオン数を増やしたときに飛程と空孔の深さ分布がどう収束するかを見ています。$10^5$ イオンの結果を正しい値とすると、種を変えた 5 本の平均は、1 本あたり $10^3$ イオンでも多くの場合に 5% 以内に入りました。5% は SRIM の阻止能そのものの精度の目安です。この結果から、順に計算しても約 20 倍、5 本を並列に走らせればさらに約 5 倍、合わせて約 100 倍速くできると見積もっています。

ただし、分けすぎにも注意が要ります。全体のイオン数を一定にして本数を増やすと、10 本を超えたあたりから、かえって誤差が大きくなりました。1 本あたりのイオンが少なすぎると、それぞれの分布のあてはめが不安定になるためと説明されています（Vaidyanathan ら 2024）。

:::caution[種を変えずに分けてはいけない]
同じ入力・同じ種のまま TRIM を何本も走らせると、どれも同じイオンの履歴を計算します。結果を平均しても、イオンの数を増やしたことにはなりません。
:::

分けて計算した結果が、1 回で計算した結果と一致するかは確かめておきます。SRIM Studio の開発で確かめた例では、SiO₂・10,000 イオンを 1 回で計算した結果と 16 に分けた結果で、空孔の総数の差は 0.07%、どの深さの区間も 3σ 以内でした（SRIM Studio README）。

### 何本並べると速くなるか

並列にすれば本数に比例して速くなる、というわけではありません。SRIM Studio の開発で測った例を挙げます（物理 16 コアの PC、3 MeV Si → SiO₂、SRIM Studio README）。

- 図を描いたままの TRIM では、K-P quick で何本並べても、全体の速さは 1 本の 1.5 倍ほどで頭打ちになりました。TRIM の画面の描画が Windows の中で互いに待ち合うためです。いちばん速かったのは、K-P quick で 2 本、Full cascade で 8 本前後でした。
- 描画を止めた TRIM では 16 本で 1 本の 7〜11 倍ほどでした（下の表）。コアの数（16）には比例しません。チャンクが小さいほど、起動や合算の決まった時間の割合が大きくなるためです。

## 実装例：SRIM Studio

:::note[このページの筆者と道具について]
SRIM Studio はこの本の著者が作った道具です。SRIM および J. F. Ziegler 氏とは関係のない**非公式**のフロントエンドで、承認も受けていません。SRIM 本体は含まないので、各自が [srim.org](http://www.srim.org) から入手します（SRIM Studio README）。
:::

SRIM Studio は、SRIM-2013 の TRIM.exe を Windows の画面アプリから並列に回して合算し、dpa と注入濃度まで出す道具です（MIT ライセンス）。上で説明した「種を変えて分け、イオン数で重み付けして平均する」を自動で行い、並列の本数はその PC で測った速さから選びます。

### 描画を止めて速くする仕組みと注意

SRIM Studio は、TRIM のプロセスのメモリの中だけで、画面を描く呼び出しを止めます。ディスク上の TRIM.exe や Windows のファイルは変えません。PC・TRIM.exe・Windows の部品の組み合わせごとに、最初に一度、止めた場合と止めない場合で 7 つの出力ファイルがバイト単位で一致することを確かめ、一致しなければ使いません（SRIM Studio README）。

| 条件（16 本） | 所要 | 描画を止めた 1 本と比べて |
|---|---|---|
| K-P quick、10,000 イオン | 13.2 秒 | 7.4 倍 |
| K-P quick、40,000 イオン | 38.8 秒 | 9.9 倍 |
| Full cascade、800 イオン | 16.0 秒 | 11 倍 |

（描画を止めた 1 本は約 100 イオン/秒、描画ありの 1 本は約 60〜70 イオン/秒。SRIM Studio README）

:::caution[使う前に知っておくこと]
- 描画を止める仕組みはほかのプロセスのメモリを書き換える動作です。**ウイルス対策ソフトが反応する可能性があります**（開発に使った PC の Microsoft Defender では検出なし）。設定でオフにできます（SRIM Studio README）。
- 論文に書くときは、「描画の呼び出しを止めて並列に計算し、止めない場合と出力がバイト単位で一致することを確かめた」と添えるのが安全です（SRIM Studio README）。
:::

### 入れ方と使い方

必要なのは Windows 10 / 11、Python 3.11 以上、Git for Windows です。入れ方と最新の手順は、[リポジトリの README](https://github.com/taichi-miya/srim-studio) にまとめています。SRIM は公式サイトの配布物を一度展開してから、`SRIM-Setup` フォルダを含むフォルダごと取り込みます。SRIM Studio は TRIM に要る部品（VB5 のランタイムと画面の部品）を自分の作業フォルダの中だけで使うので、[「インストールと最初の計算」](../../srim/00-install/)のページの SRIM-Setup で Windows に部品を入れる必要はありません。

画面の左上で「準備」と「分析」を切り替えて使います。

| 段階 | すること |
|---|---|
| 準備 1 材料 | ライブラリから材料を選び、層の厚さを決める。密度と元素ごとの E_d は、出典つきの候補から選べる |
| 準備 2 ビーム | イオンの元素・エネルギー・価数を入れる。エネルギーを下げる回転板（ディグレーダー）も付けられる |
| 準備 3 計算 | 計算モードとイオンの数を決め、少ないイオンで所要時間を見積もってから本計算を走らせる |
| 準備 4 シーケンス | いくつかの計算を順に並べて、まとめて走らせる |
| 分析 | dpa と注入濃度の深さ分布、照射の計画、論文の Methods に使える英文を出す。Excel や図にも書き出せる |

Full cascade を選んだときは、[「計算モード」](../../srim/03-calculation-modes/)のページと同じ内容の注意が出典つきで出ます。

### 結果と再現性

結果のフォルダにはチャンクごとの TRIM の出力と入力ファイル（種つき）、入力のすべてを書いた `recipe.json`、論文用の文章 `methods.txt` が残ります。チャンクごとの入力ファイルには種が書かれているので、同じ計算をそのまま再現できます。`methods.txt` には、たとえば次のような段落が入ります（数字・版・出典は計算ごと）。

> 30000 ions were simulated as 4 independent SRIM-2013 runs with different random seeds, and the per-ion depth profiles were averaged with ion-number weights (SRIM Studio 0.1.0). Displacement energies of 37 eV (Si) and 50 eV (O) were taken from Konobeyev 2017 Table 4 for Si and Zinkle & Kinoshita 1997 Table 3 (Al2O3) for O.

## 参考文献

- Ziegler JF, Biersack JP, Ziegler MD. *SRIM – The Stopping and Range of Ions in Matter*. SRIM Co. (2008), Ch. 7 TRIM Scientific Background, Ch. 8 TRIM – Setup and Input, Ch. 9 TRIM Output Files. ISBN 978-0-9654207-1-6
- Vaidyanathan VS, et al. Automation and optimization of stopping and range of ions in matter simulation runtime. *Nucl. Instrum. Methods Phys. Res. B* 552 (2024) 165372. doi:10.1016/j.nimb.2024.165372
- Miyagishi T. SRIM Studio (2026). https://github.com/taichi-miya/srim-studio （README の「並列計算の考え方と、論文での書き方」「描画を止めて高速化」）
