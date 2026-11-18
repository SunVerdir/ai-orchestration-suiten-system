#!/usr/bin/env bash
set -euo pipefail

REPO="SunVerdir/ai-orchestration-suiten-system"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

if ! command -v git >/dev/null 2>&1 || ! command -v gh >/dev/null 2>&1; then
  echo "Error: git と GitHub CLI (gh) が必要です。" >&2
  exit 1
fi
if [[ -e .git ]]; then
  echo "Error: このフォルダには既に .git があります。既存履歴へ誤接続しないため中止しました。" >&2
  exit 1
fi
if ! gh auth status >/dev/null 2>&1; then
  echo "Error: GitHub CLI の認証状態を確認できません。先に gh auth login を実行してください。" >&2
  exit 1
fi
if gh repo view "$REPO" --json nameWithOwner >/dev/null 2>&1; then
  echo "Error: $REPO は既に存在します。上書きや自動Pushは行いません。" >&2
  exit 1
fi
if ! git config --global user.name >/dev/null || ! git config --global user.email >/dev/null; then
  echo "Error: git の user.name と user.email を設定してください。" >&2
  exit 1
fi

cat <<'NOTICE'
これから新規のPublic GitHubリポジトリを作成し、このフォルダの内容を初回Pushします。
公開先: https://github.com/SunVerdir/ai-orchestration-suiten-system
公開内容: 現在のフォルダ内にある全ファイル
NOTICE
read -r -p '続行する場合は PUBLIC SunVerdir/ai-orchestration-suiten-system と入力してください: ' confirmation
if [[ "$confirmation" != "PUBLIC SunVerdir/ai-orchestration-suiten-system" ]]; then
  echo "キャンセルしました。GitHubへの変更はありません。"
  exit 0
fi

git init -b main
git add --all
git diff --cached --check
git commit -m "Initial release: AI Orchestration Suiten System"
gh repo create "$REPO" --public --source=. --remote=origin --push

echo "公開完了: https://github.com/$REPO"
