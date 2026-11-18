$ErrorActionPreference = 'Stop'
$Repo = 'SunVerdir/ai-orchestration-suiten-system'
$Root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
Set-Location $Root

function Invoke-Checked {
    param([string]$Command, [string[]]$CommandArgs)
    & $Command @CommandArgs
    if ($LASTEXITCODE -ne 0) {
        throw "コマンドが失敗したため停止しました: $Command"
    }
}

foreach ($Command in @('git', 'gh')) {
    if (-not (Get-Command $Command -ErrorAction SilentlyContinue)) {
        throw "必要なコマンドがありません: $Command"
    }
}
if (Test-Path '.git') {
    throw 'このフォルダには既に .git があります。既存履歴へ誤接続しないため中止しました。'
}
& gh auth status *> $null
if ($LASTEXITCODE -ne 0) {
    throw 'GitHub CLIの認証状態を確認できません。先に gh auth login を実行してください。'
}
& gh repo view $Repo --json nameWithOwner *> $null
if ($LASTEXITCODE -eq 0) {
    throw "$Repo は既に存在します。上書きや自動Pushは行いません。"
}
if (-not (git config --global user.name) -or -not (git config --global user.email)) {
    throw 'git の user.name と user.email を設定してください。'
}

Write-Host 'これから新規のPublic GitHubリポジトリを作成し、このフォルダ内の全ファイルを初回Pushします。'
Write-Host "公開先: https://github.com/$Repo"
$Confirmation = Read-Host '続行する場合は PUBLIC SunVerdir/ai-orchestration-suiten-system と入力してください'
if ($Confirmation -cne 'PUBLIC SunVerdir/ai-orchestration-suiten-system') {
    Write-Host 'キャンセルしました。GitHubへの変更はありません。'
    exit 0
}

Invoke-Checked 'git' @('init', '-b', 'main')
Invoke-Checked 'git' @('add', '--all')
Invoke-Checked 'git' @('diff', '--cached', '--check')
Invoke-Checked 'git' @('commit', '-m', 'Initial release: AI Orchestration Suiten System')
Invoke-Checked 'gh' @('repo', 'create', $Repo, '--public', '--source=.', '--remote=origin', '--push')
Write-Host "公開完了: https://github.com/$Repo"
