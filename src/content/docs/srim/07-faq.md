---
title: SRIM のよくあるエラーと対処法（FAQ）｜Windows 11 で動かないとき
description: SRIM が Windows 11 で起動しない・止まるなど、よくあるエラーとその対処法をまとめています。
status: review
sources:
  - 'SRIM ReadMe (English-2011), SRIM-2013 に同梱'
  - 'Ziegler JF. SRIM Setup（_SRIM Setup Message.pdf）, SRIM-2013 に同梱'
  - 'Ziegler JF, Biersack JP, Ziegler MD. SRIM – The Stopping and Range of Ions in Matter, SRIM Co. (2008), Ch. 8–9'
  - 'Miyagishi T. SRIM Studio (2026), https://github.com/taichi-miya/srim-studio （README・TRIM の挙動の記録）'
sidebar:
  label: FAQ・トラブル
  order: 7
---

<div class="rd-summary">

<p class="rd-summary-title">このページの要点</p>

SRIM が動かない原因の多くは、SRIM が使う古い Visual Basic 5 の部品（ランタイムと画面の部品）が Windows に入っていないことです。

- **起動しない**：付属の SRIM-Setup で部品を入れれば直る（[「インストール」](../../srim/00-install/)のページ）。
- **計算の途中のエラー**：入力（層の厚さ、ファイルの形式）を見直す。

</div>

## 起動しない・すぐ終わる

### 何も出ずに終わる（終了コード 0xC0000135）

TRIM.exe を起動しても、窓もエラーも出ずにすぐ終わることがあります。このときの終了コードは `0xC0000135`（必要な DLL が見つからない）です。TRIM.exe は Visual Basic 5 のランタイム `MSVBVM50.DLL` を必要とし、これが Windows に入っていないと起動できません（SRIM Studio の記録）。新しい Windows には Visual Basic 6 のランタイム（`MSVBVM60.DLL`）はあっても、5 は入っていないことがあります。

**対処：** SRIM のフォルダの `SRIM-Setup/MSVBvm50.exe` を実行するか、`SRIM-Setup/_SRIM-Setup (Right-Click).bat` を右クリックして「管理者として実行」します（SRIM Setup）。

### 「ファイルが見つからない」「正しく登録されていない」（VB のエラー 339）

起動したあと、`COMCTL32.OCX`・`COMDLG32.OCX`・`MSFLXGRD.OCX`・`RICHTX32.OCX`・`TABCTL32.OCX` のどれかが見つからない、または正しく登録されていない、というエラーが出ることがあります。VB のエラー 339 として出ることもあります（SRIM Studio の記録）。これらは画面の部品で、Windows の版や地域によっては入っていません（SRIM Setup）。

**対処：** 付属の案内は次の順に試すよう勧めています（SRIM Setup）。

1. `SRIM-Setup/SRIM-AutoSetup/SRIM-AutoSetup.exe` を管理者として実行する。
2. `SRIM-Setup/_SRIM-Setup (Right-Click).bat` を管理者として実行する。
3. 古い SRIM-2008 を一度入れる。
4. 先に `SRIM-Setup\MSVBvm50.exe` を実行する。次に 5 つの `.ocx` を `C:\Windows\SysWOW64`（64 ビット版の Windows）にコピーする（すでにあるファイルは上書きしない）。最後に、管理者として開いたコマンドプロンプトで、新しくコピーしたファイルだけを 32 ビット版の `C:\Windows\SysWOW64\regsvr32.exe` で登録する（例：`C:\Windows\SysWOW64\regsvr32.exe COMCTL32.OCX`）。

### TRIM の設定画面や阻止能の表に進めない・化合物の表が開けない

ReadMe はこの 2 つを「よくある失敗」として挙げています。どちらも画面の部品 `TABCTL32.ocx` と `COMCTL32.ocx` の版が合わないのが原因です。この 2 つの部品には Windows の版によって計 5 種類の版があり、互いに合わないことがあります（SRIM ReadMe）。

**対処：** 部品が入っていないなら、上の SRIM-Setup で入れます。すでに別の版が入っていて起きる場合は、SRIM-Setup はすでにあるファイルを飛ばすので、直りません。ReadMe は既存のファイルの名前を変えて退避し、SRIM に付属の版に差し替える方法を挙げています（SRIM ReadMe）。システムのファイルを差し替えるとほかのソフトに影響するおそれがあるので、研究室の PC では管理者に相談してください。

### 書き込めない・結果が保存されない

SRIM は計算の結果を自分のフォルダの中に書き出します。書き込みが許されていない場所（`C:\Program Files` の下など）に置くと、結果を保存できません。ReadMe は、SRIM のショートカットのプロパティで「管理者として実行」と「Windows XP（SP3）の互換モードで実行」に印を入れるよう勧めています（SRIM ReadMe）。

**対処：** 自分が書き込めて、OneDrive などの同期の対象でないフォルダに SRIM を置きます。Windows 11 では「ドキュメント」が OneDrive の同期の対象になっていることが多いので、たとえば `C:\Users\<ユーザー名>\SRIM-2013` のような場所にします。

## 入力・計算のエラー

### 数値が正しく読まれない

TRIM は、小数点が「.」（ピリオド）であることを前提にしています。Windows の地域の設定で小数点が「,」（カンマ）になっていると、入力が正しく読まれません（Ziegler ら 2008, Ch. 8）。日本語の Windows は初めから「.」なので、ふつうは問題になりません。

### 「Run-time error '62'」「Illegal Data Line」

Visual Basic のエラー 62 はファイルを最後まで読んでもデータが足りないときに出ます。とくに `TRIM.DAT`（イオンごとにエネルギー・位置・向きを変えて計算するときの入力ファイル）を使う計算で出やすいエラーです。TRIM は、各行の終わりが CR＋LF の改行で、ファイルの最後に EOF（ファイルの終わりを示す文字）があることを前提にしています。Error 62 は EOF がないとき、Illegal Data Line は行の書き方が違うときに出ます（Ziegler ら 2008, Ch. 8）。

**対処：** Word などの文書ソフトではなく、テキストエディタで `TRIM.DAT` を作り直し、改行を CR＋LF にして保存します。いまのテキストエディタはファイルの最後に EOF の文字を付けないことが多いので、エラー 62 が続くときは EOF（ASCII の 26 番の文字）が最後にあるかを確かめます。

### 反跳原子の数が上限を超えたというエラー

Full cascade でとても大きなカスケードが起きると、1 つのカスケードの反跳原子の数が、TRIM が用意している上限を超えてエラーが出ます。計算はそのまま続きます（Ziegler ら 2008, Ch. 8）。説明書（2008 年版）は上限を 20,000 個としていますが、SRIM-2013 に付属の `Data/TRIM.cfg` では 200,000 個になっています。上限は `Data/TRIM.cfg` の数値で変えられます。

## 結果がおかしい

### イオンが止まる深さの分布が途中で切れている

多くの場合、標的の層が薄すぎて、イオンが突き抜けています。突き抜けたイオンの記録（TRANSMIT.txt）は、設定画面か計算の画面で「Transmitted Ions」を有効にしたときだけ書き出されます（Ziegler ら 2008, Ch. 9）。

**対処：** 層を、予想される飛程より十分厚くします（この本の目安は 1.5〜2 倍）。標的が十分厚いのに切れているときは、データを取る深さの範囲（Viewing Window）が飛程より狭くなっていないかを確かめます（Ziegler ら 2008, Ch. 8）。

### 飛程や損傷の深さが文献とずれる

多くの場合、密度の入れ間違いです。TRIM の深さは密度に反比例して伸び縮みします（[「入力」](../../srim/02-input/)のページ）。元素から推定された密度のままになっていないかを確かめます。

### dpa が他の論文の約 2 倍になる

Full cascade の VACANCY.txt から dpa を出していないかを確かめます。Full cascade の空孔の数は K-P quick より多く出ます（[「計算モード」](../../srim/03-calculation-modes/)のページ）。

### フォルダの名前によっては動かない

TRIM は Windows の古い文字コード（ANSI）で表せるパスしか扱えません。日本語の Windows なら日本語のフォルダ名は使えますが、絵文字などの表せない文字を含むパスでは動きません（SRIM Studio の記録）。

### OneDrive の中で止まる

OneDrive などの同期フォルダの中で TRIM を走らせると、同期で TRIM が止まることがあります（SRIM Studio README）。SRIM と結果の置き場を、同期の対象でないフォルダにします。

## SRIM Studio を使うとき

SRIM Studio に固有のエラーと対処は、[SRIM Studio の README](https://github.com/taichi-miya/srim-studio) の「よくあるエラー」にまとめています。

## 参考文献

- SRIM ReadMe (English-2011). SRIM-2013 に同梱。
- Ziegler JF. SRIM Setup（`_SRIM Setup Message.pdf`）. SRIM-2013 に同梱。
- Ziegler JF, Biersack JP, Ziegler MD. *SRIM – The Stopping and Range of Ions in Matter*. SRIM Co. (2008), Ch. 8 TRIM – Setup and Input, Ch. 9 TRIM Output Files. ISBN 978-0-9654207-1-6
- Miyagishi T. SRIM Studio (2026). https://github.com/taichi-miya/srim-studio （README の「よくあるエラー」、docs/notes_trim_behavior.md）
