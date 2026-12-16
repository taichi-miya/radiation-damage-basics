"""目次の正本。ページの追加・並べ替えはここを直して make_stubs.py を回す。"""

# (ディレクトリ, [(slug, タイトル), ...])
TREE = [
    ("intro", [
        ("index", "この本の読み方と3つのコース"),
    ]),
    ("basics", [
        ("01-interaction", "放射線と物質の相互作用"),
        ("02-stopping-power", "阻止能（核的・電子的）"),
        ("03-displacement-cascade", "はじき出しとカスケード"),
        ("04-point-defects-kinetics", "点欠陥・拡散・反応速度論"),
        ("05-microstructure", "微細組織の変化"),
        ("06-property-changes", "特性の変化"),
        ("07-irradiation-conditions", "照射の場と条件"),
    ]),
    ("srim", [
        ("00-install", "SRIM のインストールと最初の計算"),
        ("01-what-is-srim", "SRIM の中身（二体衝突近似の仮定と限界）"),
        ("02-input", "入力（イオン・標的・密度・E_d・E_latt・E_surf）"),
        ("03-calculation-modes", "計算モード（K-P quick と Full cascade）"),
        ("04-output-files", "出力ファイルの読み方"),
        ("05-analysis", "解析の実務（dpa・深さ範囲・化合物）"),
        ("06-srim-studio", "SRIM Studio の使い方"),
        ("07-faq", "FAQ・トラブル"),
    ]),
    ("ceramics", [
        ("01-ceramics-specific", "セラミックスに特有の論点"),
    ]),
    ("ceramics/phenomena", [
        ("01-amorphization", "非晶質化"),
        ("02-swelling", "照射誘起膨張"),
        ("03-radiation-induced-flow", "照射誘起流動・クリープ"),
        ("04-electronic-excitation", "電子励起効果とイオントラック"),
        ("05-thermal-conductivity", "熱伝導の低下"),
        ("06-mechanical", "機械特性の変化"),
    ]),
    ("ceramics/materials", [
        ("01-sic", "SiC"),
        ("02-al2o3", "Al₂O₃"),
        ("03-mgal2o4", "MgAl₂O₄"),
        ("04-zro2-ysz", "ZrO₂・YSZ"),
        ("05-sio2", "SiO₂"),
        ("06-uo2", "UO₂"),
        ("07-nitrides", "窒化物"),
        ("08-max-phases", "MAX 相"),
    ]),
    ("ceramics/applications", [
        ("01-applications", "用途（核融合・核分裂・宇宙・半導体）"),
    ]),
    ("experiments/accelerators", [
        ("01-accelerator-types", "加速器の種類（静電・タンデム・サイクロトロン・線形）"),
        ("02-ion-sources", "イオン源"),
        ("03-beam-transport", "ビームの輸送と制御（電磁石・レンズ・走査）"),
        ("04-energy-calibration", "エネルギーの校正"),
    ]),
    ("experiments/practice", [
        ("01-beam-current-fluence", "電流と照射量の測り方"),
        ("02-vacuum-flanges", "真空とフランジ（規格と締め方）"),
        ("03-heating", "試料の加熱"),
        ("04-temperature", "温度の測り方"),
        ("05-windows", "窓材料"),
        ("06-cautions", "材料照射で気を付けること"),
    ]),
    ("experiments/facilities", [
        ("01-japan-accelerators", "日本国内の加速器施設"),
        ("02-neutron-irradiation", "中性子照射の方法"),
        ("03-research-reactors", "材料照射に使う研究用原子炉（常陽・JMTR・HFIR・BR2 など）"),
    ]),
    ("experiments/testing", [
        ("01-mechanical-tests", "照射材の機械試験"),
        ("02-micro-tests", "微小試験"),
    ]),
    ("appendix", [
        ("01-glossary", "用語集（日英対訳）"),
        ("02-symbols", "記号表"),
        ("03-ed-table", "E_d の表"),
        ("04-references", "文献一覧"),
        ("05-writing-rules", "執筆規約"),
    ]),
]
