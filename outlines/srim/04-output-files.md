# 出力ファイルの読み方

読者: 学部4年〜修士1年。TRIM を1回走らせた人。
ページの目的: 主な出力ファイルの列の意味と単位を理解し、正しい列を取り出せるようになる。

## 01 出力ファイルの一覧
- 書くこと: RANGE.txt、VACANCY.txt、NOVAC.txt、IONIZ.txt、PHONON.txt、E2RECOIL.txt、LATERAL.txt、TDATA.txt、COLLISON.txt、BACKSCAT.txt・TRANSMIT.txt・SPUTTER.txt の役割を一覧で。
- 形式: 表（ファイル・中身・単位・主な使い道）。
- 字数: 600字程度

## 02 RANGE.txt：止まったイオンの深さ分布
- 書くこと: 列の意味と単位（(atoms/cm³)/(atoms/cm²)）、照射量を掛けると濃度になること、平均飛程と飛程のばらつき。
- 式: 濃度 = 列の値 × 照射量 Φ。
- 字数: 700字程度

## 03 VACANCY.txt と NOVAC.txt：空孔と置換衝突
- 書くこと: 単位（vacancies/(Å·ion)）。K-P quick では「イオンによる空孔＋反跳原子による空孔」の和を使い、Full cascade では元素ごとの列の和を使う（Knock-Ons は足さない）こと。NOVAC.txt の置換衝突。
- 字数: 900字程度

## 04 IONIZ.txt と PHONON.txt：エネルギーの行き先
- 書くこと: 電子励起と格子振動に渡るエネルギーの深さ分布、イオン分と反跳原子分の区別、合計がイオンのエネルギーになること。
- 字数: 600字程度

## 05 E2RECOIL.txt と COLLISON.txt：反跳原子
- 書くこと: 反跳原子に渡ったエネルギー、損傷エネルギー（T_dam）を使った NRT の dpa の出し方につながること。COLLISON.txt が大きくなる理由。
- 字数: 600字程度

## 06 TDATA.txt と計算条件の記録
- 書くこと: 計算の条件がどこに残るか、論文の Methods に書くべき項目（SRIM の版、計算モード、E_d、イオン数）。
- 字数: 400字程度
