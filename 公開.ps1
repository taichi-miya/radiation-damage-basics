# 手元で直したページを検査して公開する。使い方: .\公開.ps1 "直した内容のひとこと"
param([string]$msg = "Edit pages")
Set-Location $PSScriptRoot
git pull -q
python scripts/check_pages.py
if ($LASTEXITCODE -ne 0) { Write-Host "検査で止まりました。上の行を直してください。"; exit 1 }
git add src/content outlines
git commit -m $msg
git push
Write-Host "push しました。1 分ほどでサイトに反映されます。"
