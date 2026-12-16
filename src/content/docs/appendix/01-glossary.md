---
title: 用語集（日英対訳）｜照射損傷の用語
description: この本で使う照射損傷の用語を、日本語と英語の対訳と短い説明でまとめます。論文を読むときや、英語で発表するときの参考にもなります。
status: review
sources:
  - 'この本の各ページの記述をまとめたもの'
sidebar:
  label: 用語集
  order: 1
---

この本で使う主な用語を、日本語と英語の対訳と短い説明でまとめました。詳しい説明はリンク先のページにあります。

## 照射と衝突

| 日本語 | 英語 | 説明 |
|---|---|---|
| 照射損傷 | radiation damage | 放射線が当たって、材料の原子の並びが乱れること。またその結果の性質の変化 |
| はじき出し | displacement | 原子が衝突で元の位置から押し出されること |
| はじき出しエネルギー | displacement threshold energy（$E_d$） | 原子をはじき出すのに要る最小のエネルギー（[「E_d の表」](../03-ed-table/)） |
| 一次はじき出し原子（PKA） | primary knock-on atom | 入射した粒子に最初にはじき出された原子 |
| 衝突カスケード | collision cascade | PKA が次々に原子をはじき出してできる、衝突の連なり（[「はじき出しとカスケード」](../../basics/03-displacement-cascade/)） |
| 熱スパイク | thermal spike | カスケードや速いイオンの通り道が、一瞬だけ非常に熱くなった状態 |
| 損傷エネルギー | damage energy | PKA のエネルギーのうち、原子の衝突に使われる分 |
| dpa | displacements per atom | 1 個の原子が平均で何回はじき出されたかを表す照射量 |
| フレンケル対 | Frenkel pair | はじき出しでできた、空孔と格子間原子の組 |
| イオンビームミキシング | ion beam mixing | 照射で、異なる物質の境目の原子が混ざること |
| 照射量（フルエンス） | fluence | 単位面積あたりに当たった粒子の数 |
| 照射の速さ（フラックス） | flux | 単位面積・単位時間あたりに当たる粒子の数 |

## 阻止能と飛程

| 日本語 | 英語 | 説明 |
|---|---|---|
| 阻止能 | stopping power | 荷電粒子が進む距離あたりに失うエネルギー（[「阻止能」](../../basics/02-stopping-power/)） |
| 核的阻止能 | nuclear stopping power | 原子核との衝突で失う分 |
| 電子的阻止能 | electronic stopping power | 電子の励起で失う分 |
| 射影飛程 | projected range | 入射した方向にそって測った、イオンが止まる深さ |
| 二体衝突近似 | binary collision approximation（BCA） | 衝突を 2 つの原子どうしの衝突の積み重ねとして計算する近似。SRIM の考え方（[「SRIM の中身」](../../srim/01-what-is-srim/)） |
| 速い重イオン | swift heavy ion | エネルギーが高く、電子的阻止能が大きい重いイオン |
| イオントラック | ion track | 速い重イオンの通り道にそってできる、細長い損傷の領域（[「電子励起効果とイオントラック」](../../ceramics/phenomena/04-electronic-excitation/)） |
| ヒロック | hillock | イオントラックが表面に出たところにできる、小さな盛り上がり |
| チャネリング | channeling | 結晶の原子の列のあいだを、イオンが深くまで進む現象 |

## 欠陥と微細組織

| 日本語 | 英語 | 説明 |
|---|---|---|
| 空孔 | vacancy | 原子が抜けた位置 |
| 格子間原子 | interstitial | 本来の位置のあいだに入った原子 |
| アンチサイト欠陥 | antisite defect | 化合物で、2 種類の原子が互いの位置に入れ替わった欠陥 |
| 副格子 | sublattice | 化合物の中で、1 種類の原子だけが並ぶ格子 |
| シンク | sink | 点欠陥を吸い込んで消す場所（転位、粒界、表面など） |
| 再結合 | recombination | 空孔と格子間原子が出会って消えること |
| 転位ループ | dislocation loop | 点欠陥が円盤状に集まってできた、輪の形の転位 |
| フランクループ | Frank loop | 積層欠陥をもつ転位ループ |
| ブラックスポット | black spot | 電子顕微鏡で黒い点に見える、小さな欠陥の集まり |
| ボイド | void | 空孔が集まってできた空洞 |
| バブル | bubble | 中に気体（He など）を含む空洞 |
| 色中心 | color center | 光を吸収する点欠陥（[「Al₂O₃」](../../ceramics/materials/02-al2o3/)、[「SiO₂」](../../ceramics/materials/05-sio2/)） |
| 照射誘起偏析 | radiation-induced segregation | 照射で、元素が粒界などに集まったり減ったりすること |

## 照射効果

| 日本語 | 英語 | 説明 |
|---|---|---|
| 非晶質化 | amorphization | 照射で結晶の並びが失われること（[「非晶質化」](../../ceramics/phenomena/01-amorphization/)） |
| 臨界非晶質化線量 | critical amorphization dose | 完全に非晶質になる照射量 |
| 照射誘起膨張（スエリング） | radiation-induced swelling | 照射で体積が増えること（[「照射誘起膨張」](../../ceramics/phenomena/02-swelling/)） |
| ボイドスエリング | void swelling | ボイドができて体積が増えること |
| 緻密化 | compaction、densification | 照射で密度が上がること（シリカガラスなど） |
| 照射誘起流動 | radiation-induced flow | 照射で、材料が流れるように変形すること（[「照射誘起流動・クリープ」](../../ceramics/phenomena/03-radiation-induced-flow/)） |
| 照射クリープ | irradiation creep | 照射のもとで、応力の向きに少しずつ変形が進むこと |
| イオンハンマリング | ion hammering | 速い重イオンで、非晶質の材料がビームに垂直な向きに伸びる変形 |
| 照射硬化 | irradiation hardening | 照射で、硬さや降伏応力が上がること |
| 照射脆化 | irradiation embrittlement | 照射で、材料が壊れやすくなること |
| 延性脆性遷移温度（DBTT） | ductile-to-brittle transition temperature | これより低い温度では、材料がもろく壊れる温度（[「特性の変化」](../../basics/06-property-changes/)） |
| 熱伝導率の低下 | thermal conductivity degradation | 照射でできた欠陥が熱を運ぶ振動を散乱し、熱が伝わりにくくなること（[「熱伝導の低下」](../../ceramics/phenomena/05-thermal-conductivity/)） |
| 動的回復 | dynamic recovery | 照射しているあいだに、欠陥が動いて消えていくこと |

## 照射の方法と試験

| 日本語 | 英語 | 説明 |
|---|---|---|
| イオン照射 | ion irradiation | 加速器でイオンを当てる照射。中性子照射の代わりに使うことが多い |
| 中性子照射 | neutron irradiation | 原子炉などで中性子を当てる照射（[「中性子照射の方法」](../../experiments/facilities/02-neutron-irradiation/)） |
| その場観察 | in situ observation | 照射しながら、電子顕微鏡などで変化を観察すること |
| 照射後試験 | post-irradiation examination（PIE） | 照射したあとの試料を調べる試験 |
| ナノインデンテーション | nanoindentation | 小さな圧子を押し込んで、ごく浅い層の硬さや弾性率を測る方法（[「微小試験」](../../experiments/testing/02-micro-tests/)） |
| マイクロピラー圧縮 | micropillar compression | 小さな柱を削り出して押し縮め、強度を測る方法 |
| シャルピー衝撃試験 | Charpy impact test | 切り欠きのある試験片を振り子で叩き、吸収エネルギーを測る試験（[「照射材の機械試験」](../../experiments/testing/01-mechanical-tests/)） |
| ラザフォード後方散乱 | Rutherford backscattering spectrometry（RBS） | 後ろにはね返ったイオンのエネルギーから、組成や結晶の乱れを測る方法 |
