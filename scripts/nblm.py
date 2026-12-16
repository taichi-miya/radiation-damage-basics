"""NotebookLM との往復を半自動にする。

使い方:
  python scripts/nblm.py loop srim/03-calculation-modes
    → 次の節の依頼文をクリップボードに入れる。NotebookLM に貼って、返答をコピーし、Enter。
      返答を検査して drafts/<ページ>/<節>.md に保存し、次の節へ。q で中断（続きから再開できる）。
  python scripts/nblm.py build srim/03-calculation-modes
    → drafts の全節をつないで src/content/docs/<ページ>.md を status: draft で書き出す。
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTLINES, DRAFTS, DOCS = ROOT / "outlines", ROOT / "drafts", ROOT / "src" / "content" / "docs"

PROMPT = """あなたは照射損傷の日本語教科書の執筆者です。ソースに基づき、次の1節だけを書いてください。

【ページ】{title}
{preamble}
【この節】{sid} {heading}
{spec}

【書き方の約束】
- 1行目は必ず「=== {page}#{sid} ===」、2行目は「## {heading}」。
- です・ます調。専門用語は初出で英語を括弧で併記（例：はじき出しエネルギー（displacement energy, E_d））。
- 式は LaTeX。インラインは $...$、別行は $$...$$。
- ソースの文章を写さず、自分の言葉で説明する。図表の転載はしない。
- 事実ごとにどのソースに基づくかが分かるようにする。
- 最後に「出典:」の行を置き、その下に使った文献を「- 著者, 雑誌名 巻 (年) ページ, doi:...」の形で1行ずつ。DOI が無い本は ISBN。
- この節以外（前置き・まとめ・次の節）は書かない。
"""

MARK = re.compile(r"^\s*=+\s*([\w/\-]+)#(\d+)\s*=+\s*$", re.M)


def clip_set(text: str) -> None:
    tmp = DRAFTS / ".clip.txt"
    tmp.parent.mkdir(parents=True, exist_ok=True)
    tmp.write_text(text, encoding="utf-8")
    subprocess.run(["powershell", "-NoProfile", "-Command",
                    f"Set-Clipboard -Value (Get-Content -Raw -Encoding UTF8 -LiteralPath '{tmp}')"], check=True)


def clip_get() -> str:
    r = subprocess.run(["powershell", "-NoProfile", "-Command",
                        "[Console]::OutputEncoding=[Text.Encoding]::UTF8; Get-Clipboard -Raw"],
                       capture_output=True, check=True)
    return r.stdout.decode("utf-8")


def read_outline(page: str):
    text = (OUTLINES / f"{page}.md").read_text(encoding="utf-8")
    title = re.search(r"^# (.+)$", text, re.M).group(1).strip()
    parts = re.split(r"^## (\d+) (.+)$", text, flags=re.M)
    preamble = parts[0].split("\n", 1)[1].strip() if "\n" in parts[0] else ""
    secs = [(parts[i], parts[i + 1].strip(), parts[i + 2].strip()) for i in range(1, len(parts), 3)]
    return title, preamble, secs


def clean(ans: str) -> str:
    """NotebookLM の癖を直す: 太字の ** 残り、引用番号 [1] [2, 3]、行末空白。"""
    ans = ans.replace("\r\n", "\n")
    ans = re.sub(r"\s?\[\d+(?:[,\s\-–]+\d+)*\]", "", ans)
    ans = "\n".join(l.rstrip() for l in ans.split("\n"))
    return ans.strip() + "\n"


def check(ans: str, page: str, sid: str) -> list[str]:
    errs = []
    m = MARK.search(ans)
    if not m:
        errs.append("1行目の「=== ページ#節 ===」がありません（返答全体をコピーしましたか？）")
    elif (m.group(1), m.group(2)) != (page, sid):
        errs.append(f"別の節の返答です（{m.group(1)}#{m.group(2)}）")
    if not re.search(r"^出典[:：]", ans, re.M):
        errs.append("「出典:」の行がありません")
    if ans.count("$$") % 2:
        errs.append("$$ の数が奇数です（式が閉じていない）")
    return errs


def loop(page: str) -> None:
    title, preamble, secs = read_outline(page)
    out = DRAFTS / page
    out.mkdir(parents=True, exist_ok=True)
    todo = [s for s in secs if not (out / f"{s[0]}.md").exists()]
    print(f"{title}: 全{len(secs)}節・残り{len(todo)}節")
    for sid, heading, spec in todo:
        clip_set(PROMPT.format(title=title, preamble=preamble, sid=sid, heading=heading, spec=spec, page=page))
        print(f"\n[{sid} {heading}] 依頼文をクリップボードに入れました。NotebookLM に貼り、返答をコピーして Enter（q で中断）")
        while True:
            if input("> ").strip().lower() == "q":
                return
            ans = clean(clip_get())
            errs = check(ans, page, sid)
            if not errs:
                break
            print("  取り込めません: " + " / ".join(errs) + "。直してコピーし直し、Enter。")
        body = MARK.sub("", ans, count=1).lstrip()
        (out / f"{sid}.md").write_text(body, encoding="utf-8")
        print(f"  保存: drafts/{page}/{sid}.md")
    print("\n全節そろいました。次は: python scripts/nblm.py build " + page)


def build(page: str) -> None:
    title, _, secs = read_outline(page)
    bodies, sources = [], []
    for sid, _, _ in secs:
        p = DRAFTS / page / f"{sid}.md"
        if not p.exists():
            sys.exit(f"{sid} がまだありません")
        text = p.read_text(encoding="utf-8")
        main, _, src = re.split(r"^(出典[:：])", text, maxsplit=1, flags=re.M)
        bodies.append(main.strip())
        for line in src.splitlines():
            s = line.strip().lstrip("-・* ").strip()
            if s and s not in sources:
                sources.append(s)
    dst = DOCS / f"{page}.md"
    order = re.search(r"^\s+order:\s*(\d+)", dst.read_text(encoding="utf-8"), re.M) if dst.exists() else None
    fm = ["---", f"title: {title}", "status: draft", "sources:"]
    fm += [f"  - {s!r}" if ":" in s else f"  - {s}" for s in sources]
    fm += ["sidebar:", f"  order: {order.group(1) if order else 1}", "---", ""]
    note = ":::caution\nこのページは下書きです（NotebookLM 作成・未検証）。\n:::\n"
    refs = "\n## 参考文献\n\n" + "\n".join(f"- {s}" for s in sources) + "\n"
    dst.write_text("\n".join(fm) + note + "\n" + "\n\n".join(bodies) + "\n" + refs, encoding="utf-8")
    print(f"書き出し: {dst.relative_to(ROOT)}（出典 {len(sources)} 件）")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("loop", "build"):
        sys.exit(__doc__)
    (loop if sys.argv[1] == "loop" else build)(sys.argv[2])
