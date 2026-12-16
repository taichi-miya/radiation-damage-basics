# はじめての照射損傷 ― 金属とセラミックス

*Basics of Radiation Damage in Solids: Metals and Ceramics — A Beginner's Guide*

照射損傷の基礎・SRIM/TRIM の日本語マニュアル・セラミックスの照射効果を、出典つきでまとめる Web 教科書（Astro Starlight）。

## 書く流れ（NotebookLM 半自動）

1. 目次の正本は `scripts/tree.py`。ページを足したら `python scripts/make_stubs.py`。
2. ページごとに節の設計を `outlines/<部>/<ページ>.md` に書く（`## 01 見出し` ＋ 書くこと・字数）。
3. `python scripts/nblm.py loop <部>/<ページ>` を実行し、次を節の数だけくり返す。
   依頼文が自動でクリップボードに入る → NotebookLM に貼る → 返答をコピー → ターミナルで Enter。
   取り込める形か（印・出典・式の閉じ）を検査し、`drafts/` に保存する。途中で q を押しても続きから再開できる。
4. `python scripts/nblm.py build <部>/<ページ>` でページにまとめる（status: draft）。
5. Claude が事実・式・出典を確かめて直し、status を review にする。本人が確認したら done にする。

## 検査とプレビュー

- `python scripts/check_pages.py` … 目次との食い違い、出典の無い下書きを検出する（GitHub Actions でも実行）。
- `npm run dev` … http://localhost:4321

## 執筆の約束

- 教科書や論文の文章・図を写さない。自分の言葉で書き、出典（DOI／ISBN）を付ける。
- status の段階：stub（執筆前）→ draft（下書き）→ review（検証済み）→ done（確認済み）。
- 英語版は `src/content/docs/en/` に同じパスで置く（今は日本語のみ）。

## ライセンス

- 文章・図（`src/content/`・`outlines/`・`drafts/`）: [CC BY 4.0](LICENSE-CONTENT)（© 2026 Taichi Miyagishi）
- コード: [MIT](LICENSE)

## 本人が直すとき

- **ブラウザで（いちばん簡単）**：各ページの下の「ページを編集」→ GitHub の画面で直して「Commit changes」。1 分ほどでサイトに出る。スマホでもできる。
- **手元で**：`src/content/docs/` の `.md` をエディタで直し、`.\公開.ps1 "ひとこと"`（検査→commit→push）。
- 確認が済んだページは、先頭の `status: review` を `status: done` にし、`banner:` の 2 行を消す。
