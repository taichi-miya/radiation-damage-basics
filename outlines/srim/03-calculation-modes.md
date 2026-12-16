# 計算モード（K-P quick と Full cascade）

読者: 学部4年〜修士1年。SRIM を初めて使う人。
ページの目的: 2つの計算モードの違いを理解し、dpa を出す目的なら K-P quick を選べるようになる。

## 01 SRIM/TRIM の計算モードの一覧
- 書くこと: TRIM の「Type of TRIM Calculation」にある選択肢と、それぞれが何を追うか。
- 字数: 600字程度

## 02 K-P quick の仕組み
- 書くこと: 反跳原子の先を Kinchin-Pease（NRT 修正）の式で見積もること。係数 0.8 の意味。
- 式: NRT の式を LaTeX（$$ ... $$）で。
- 字数: 800字程度

## 03 Full cascade の仕組み
- 書くこと: 反跳原子を1つずつ追うこと。計算時間。各元素の副格子ごとの情報が得られること。
- 字数: 800字程度

## 04 どちらを選ぶか
- 書くこと: dpa を比べる目的なら K-P quick（Stoller ら 2013）。Full cascade の VACANCY.txt から出した空孔数は多めに出る（Agarwal ら 2021）。Full cascade が必要な場面（スパッタリング、副格子ごとの反跳）。
- 形式: 判断の表を1つ入れる。
- 字数: 800字程度
