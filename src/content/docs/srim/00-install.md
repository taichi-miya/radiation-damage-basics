---
title: SRIM のインストールと使い方入門｜日本語で最初の TRIM 計算まで
description: SRIM-2013 を Windows に入れる手順と、最初の TRIM 計算を動かして結果を確かめるまでを日本語で説明します。
status: review
sources:
  - 'SRIM ReadMe (English-2011), SRIM-2013 に同梱'
  - 'Ziegler JF. SRIM Setup（_SRIM Setup Message.pdf）, SRIM-2013 に同梱'
  - 'Ziegler JF, Biersack JP, Ziegler MD. SRIM – The Stopping and Range of Ions in Matter, SRIM Co. (2008), Ch. 8–9'
  - 'Miyagishi T. SRIM Studio (2026), https://github.com/taichi-miya/srim-studio （TRIM の挙動の記録）'
sidebar:
  label: インストールと最初の計算
  order: 0
---

<div class="rd-summary">

<p class="rd-summary-title">このページの要点</p>

SRIM は srim.org から入手し、Windows で動かします。

- **入手**：srim.org から。
- **準備**：SRIM は古い Visual Basic で作られているので、今の Windows には足りない部品がある。付属の SRIM-Setup で部品を入れてから、SRIM.exe を起動する。
- **最初の計算**：イオン・エネルギー・標的・層の厚さ・密度を入れて「Save Input & Run TRIM」を押す。

</div>

## 入手

SRIM は、作者の J. F. Ziegler が公式サイト（[www.srim.org](http://www.srim.org)）で配布しています。今のバージョンは SRIM-2013 です。配布されるファイルは自己展開形式です。ReadMe の手順は次のとおりです（SRIM ReadMe）。

1. 空の専用のフォルダを作り、ダウンロードしたファイルをそこへ移す。
2. ファイルの拡張子が `.e` になっているので、`.exe` に名前を変える。Windows の既定の設定では拡張子が見えないので、エクスプローラーの「表示」で拡張子を表示してから変えます。
3. 実行すると、SRIM のファイル一式がそのフォルダに展開される。

置き場所は次の点に気をつけて選びます。

- **自分が書き込めるフォルダに置く。** SRIM は計算の結果を自分のフォルダの中に書き出します。書き込めない場所では結果が保存できません（SRIM ReadMe）。
- **フォルダの名前（パス）は、迷ったら半角英数字だけにする（例：`C:\SRIM-2013`）。** SRIM は Windows の古い文字コード（ANSI）でファイルを開きます。日本語の Windows なら漢字・かなのパスでも動きますが、絵文字などの表せない文字を含むパスでは開けません（SRIM Studio の記録）。
- **OneDrive などの同期フォルダは避ける。** 計算中に同期が走ると、ファイルの書き込みと競合することがあります。

## 足りない部品を入れる（SRIM-Setup）

SRIM は Microsoft Visual Basic 5 で作られていて、動かすには次の 7 つの部品が要ります。Windows の版や地域によっては、これらが入っていません（SRIM Setup）。

| 部品 | 役割 |
|---|---|
| MSVBvm50.exe | Visual Basic 5 のランタイム（SRIM を動かす土台） |
| ComCtl32.ocx・ComDlg32.ocx・MSFlxGrd.ocx・RichTx32.ocx・TabCtl32.ocx | 画面の部品（ダイアログ、表、ツールバーなど） |
| LineDraw.ttf | ギリシャ文字などを表示するフォント |

SRIM のフォルダの中の `SRIM-Setup` に、これらと入れ方が用意されています。付属の案内は 4 つの方法を挙げていて、上から順に試し、うまくいかなければ次の方法へ進むよう勧めています（SRIM Setup）。

1. **`SRIM-Setup/SRIM-AutoSetup/SRIM-AutoSetup.exe` を右クリックして「管理者として実行」する。** 入れる場所（`C:\Program Files (x86)` など）を聞かれますが、形だけのものなので、そのまま OK を押します。すでに入っている部品のエラーが出たら飛ばして続けます。最後に、`SRIM-Setup` の中の `LineDraw.ttf` を `C:\Windows\Fonts` にコピーしてフォントを入れます。
2. **`SRIM-Setup/_SRIM-Setup (Right-Click).bat` を右クリックして「管理者として実行」する。** 黒い画面が開き、1 段階ずつ止まりながら部品を入れるので、Enter キーで進めます。最後にフォントの画面が開くので、上の「インストール」を押します。このバッチは部品を `SRIM-Setup` フォルダに置いたまま登録するので、あとから SRIM のフォルダを動かすと部品が見つからなくなります。うまくいかないときは方法 4 に進みます。
3. 古い SRIM-2008 を一度入れる。部品が一緒に入ることがある。
4. 手で入れる。先に `SRIM-Setup\MSVBvm50.exe` を実行します。次に 5 つの `.ocx` を `C:\Windows\SysWOW64`（64 ビット版の Windows）にコピーします（すでにあるファイルは上書きしない）。最後に、管理者として開いたコマンドプロンプトで、新しくコピーしたファイルだけを 32 ビット版の `C:\Windows\SysWOW64\regsvr32.exe` で登録します（例：`C:\Windows\SysWOW64\regsvr32.exe COMCTL32.OCX`）。

:::caution[システムのフォルダを書き換える操作です]
方法 1・2・4 は、管理者の権限で Windows に部品を加えて登録します。大学や研究室の PC では、管理者に相談してから行ってください。この本の著者が作った SRIM Studio は、システムを変えずに、必要な部品を自分の作業フォルダの中だけで使って TRIM を動かします（[「高速化と SRIM Studio」](../../srim/06-srim-studio/)のページ）。
:::

## 起動の確認

`SRIM.exe` を起動すると、最初の画面が開きます。ここから「Stopping/Range Tables」（阻止能と飛程の表）と「TRIM Calculation」（TRIM の計算）に進めます。

ReadMe はよくある 2 つの失敗として、「Stopping and Range Tables や TRIM Setup の画面に進めない」と「化合物の表（Compound Dictionary）が開けない」を挙げています。どちらも画面の部品（TabCtl32.ocx と ComCtl32.ocx）が古いか、版が合わないのが原因です（SRIM ReadMe）。起動しないときや、エラーが出るときは[「FAQ・トラブル」](../../srim/07-faq/)のページを見てください。

:::note[小数点の設定]
TRIM は Windows の地域の設定で小数点が「.」（ピリオド）であることを前提にしています（Ziegler ら 2008, Ch. 8）。日本語の Windows は初めから「.」なので、ふつうは問題になりません。
:::

## 最初の TRIM 計算

例として、3 MeV のシリコン（Si）イオンを、厚さ 2 µm の炭化ケイ素（SiC）に当てる計算をします。入力の各欄の意味は[「入力」](../../srim/02-input/)のページで詳しく説明しています。

1. `SRIM.exe` から「TRIM Calculation」を選び、TRIM の設定画面（TRIM Setup）を開く。
2. 右上の計算の種類で、**Ion Distribution and Quick Calculation of Damage**（K-P quick）を選ぶ（理由は[「計算モード」](../../srim/03-calculation-modes/)のページ）。
3. イオンの欄で、元素に Si、エネルギーに 3000（単位は keV）を入れる。質量は自動で入る。
4. 標的の欄で、層の厚さを 2 µm（単位を選んで入れる。Å なら 20000）にし、元素に Si と C を入れて、組成比をどちらも 1 にする。
5. 密度を確かめる。TRIM が元素から推定した値は、SiC の実際の密度と違うので、使う試料の密度（例：3.21 g/cm³）を入れる。元素と組成比を決めてから、最後に密度を確かめます。
6. 元素ごとのはじき出しエネルギー（Disp.）を、文献から選んだ値に直す（この本の例題では Si に 35 eV、C に 21 eV を使っています。選び方は[「入力」](../../srim/02-input/)のページ）。
7. 計算するイオンの数を入れる（まずは 1000 個ほど）。
8. 「**Save Input & Run TRIM**」を押す。

計算中は、イオンの軌跡や分布の図が画面に描かれます。図を描きながらの計算は遅くなるので、多くのイオンを計算するときは図の表示を減らします（Ziegler ら 2008, Ch. 9）。

## 結果の置き場所

計算が終わると、結果はテキストファイルとして書き出されます。説明書では、置き場所は SRIM のフォルダの中の `SRIM Outputs` です（Ziegler ら 2008, Ch. 9）。ただし、TRIM.exe を自動実行で直接動かしたときは、主な出力（VACANCY.txt・RANGE.txt・TDATA.txt など 8 つ）が `SRIM Outputs` ではなく TRIM.exe と同じフォルダに書き出されることが分かっています（SRIM Studio の記録）。見つからないときは、両方を確かめてください。空孔の数は VACANCY.txt、イオンの止まった位置は RANGE.txt、計算の条件は TDATA.txt です。読み方は[「出力ファイルの読み方」](../../srim/04-output-files/)のページで説明しています。

:::tip[結果をすぐ別の場所へ移す]
次の計算を始めると、同じ名前のファイルが上書きされます。計算が終わるたびに、条件の分かる名前のフォルダへ移しておきます。
:::

## 参考文献

- SRIM ReadMe (English-2011). SRIM-2013 に同梱。
- Ziegler JF. SRIM Setup（`_SRIM Setup Message.pdf`）. SRIM-2013 に同梱。
- Ziegler JF, Biersack JP, Ziegler MD. *SRIM – The Stopping and Range of Ions in Matter*. SRIM Co. (2008), Ch. 8 TRIM – Setup and Input, Ch. 9 TRIM Output Files. ISBN 978-0-9654207-1-6
- Miyagishi T. SRIM Studio (2026). https://github.com/taichi-miya/srim-studio （docs/notes_trim_behavior.md）
