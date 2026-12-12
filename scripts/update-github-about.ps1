# AIoS v4 GitHub About updater
# 使い方（リポジトリのルートで実行）:
#   powershell -ExecutionPolicy Bypass -File .\scripts\update-github-about.ps1
# 前提: GitHub CLI (gh) がインストール済みで、gh auth login 済みであること。
$ErrorActionPreference = 'Stop'

$Repo = 'SunVerdir/ai-orchestration-suiten-system'
$Description = @'
複数AIの違いを、根拠を確かめる問いへ。無料・低廉なAIエージェントで研究NPOの政策形成・試作と業務プロセス改革を支援するAI創発システム「AIオーケストレーション萃点システム（AIoS）」v4。6層アーキテクチャ、Python教材、評価プロトコル、Windows設置。人の最終判断を中心に据え、効果は今後測定。論文 DOI: 10.5281/zenodo.25113831。 / AIoS v4: low-cost, human-centered AI orchestration for policy prototyping and business-process reform. Paper DOI: 10.5281/zenodo.25113831.
'@
$Description = $Description.Trim()
$Homepage = 'https://www.sunverdir.com/ai-orchestration-suiten-system'

$NewTopics = @(
    'aios',
    'suiten-system',
    'multi-agent',
    'ai-agents',
    'anti-consensus',
    'regional-ax',
    'local-first',
    'evaluation-protocol',
    'working-paper',
    'zenodo',
    'generative-ai',
    'society5'
)

if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
    throw 'GitHub CLI (gh) が見つかりません。https://cli.github.com/ からインストールしてください。'
}

Write-Host 'GitHub CLIの認証状態を確認しています...' -ForegroundColor Cyan
& gh auth status
if ($LASTEXITCODE -ne 0) {
    throw 'GitHub CLIが未認証です。先に gh auth login を実行してください。'
}

Write-Host "説明文の文字数: $($Description.Length)" -ForegroundColor Cyan
Write-Host "追加候補のTopics: $($NewTopics.Count)" -ForegroundColor Cyan

Write-Host '説明文とHomepageを更新しています...' -ForegroundColor Cyan
& gh repo edit $Repo --description $Description --homepage $Homepage
if ($LASTEXITCODE -ne 0) {
    throw '説明文またはHomepageの更新に失敗しました。'
}

Write-Host 'v4向けTopicsを追加しています...' -ForegroundColor Cyan
foreach ($Topic in $NewTopics) {
    & gh repo edit $Repo --add-topic $Topic
    if ($LASTEXITCODE -ne 0) {
        throw "Topicの追加に失敗しました: $Topic"
    }
}

Write-Host '更新後のAboutを確認しています...' -ForegroundColor Cyan
& gh api "repos/$Repo" --jq '{description: .description, homepage: .homepage}'
& gh api "repos/$Repo/topics" --jq '.names[]'

$TopicCount = (& gh api "repos/$Repo/topics" --jq '.names | length')
Write-Host "Topics数: $TopicCount（上限20）" -ForegroundColor Green
Write-Host '完了しました。' -ForegroundColor Green
