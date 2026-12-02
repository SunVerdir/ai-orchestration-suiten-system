<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# ローカルPCでフォルダを差し替え、GitHubへPushする手順

この配布版からGitHubへの接続・コミット・Pushは行っていません。以下は、利用者自身が公開内容を確認してから、既存リポジトリ `SunVerdir/ai-orchestration-suiten-system` に反映する手順です。

## 1. バックアップとZIP展開

1. この制作フォルダと一緒に案内されたZIP配布版をダウンロードし、展開します。中にあるフォルダ名は `ai-orchestration-suiten-system` です。
2. 既存のローカル作業フォルダを別の場所へコピーし、未コミット変更やローカルだけのファイルを保全します。
3. 配布版の中身を確認し、提案書、APIキー、非公開資料、個人情報、不要な画面・ログが入っていないことを確かめます。

## 2. 既存リポジトリの作業コピーを用意

ローカルに正しいGitクローンがすでにある場合は、そのフォルダで作業します。`.git` フォルダは削除・上書きしないでください。まだクローンがない場合は、GitHub公式リポジトリを別フォルダにcloneします。

```bash
git clone https://github.com/SunVerdir/ai-orchestration-suiten-system.git
cd ai-orchestration-suiten-system
git status --short --branch
```

GitHub上の既存履歴と作業ブランチを確認します。未コミット変更がある場合は、先に退避またはコミットしてください。

## 3. 配布版の内容をコピー

展開した `ai-orchestration-suiten-system` フォルダの**中身**をGitクローンのルートへコピーします。Windowsではエクスプローラーでコピー、macOS/Linuxでは例として次を実行できます。`SOURCE` は展開したフォルダの実際の場所に置き換えてください。

```bash
# 既存クローンのルートへ移動してから実行
cp -a /path/to/ai-orchestration-suiten-system/. .
```

Windows PowerShellの例：

```powershell
Copy-Item "C:\path\ai-orchestration-suiten-system\*" -Destination . -Recurse -Force
Copy-Item "C:\path\ai-orchestration-suiten-system\.github" -Destination . -Recurse -Force
```

コピー後、配布版の**ルート直下**に `README.md`、`VISION.md`、`assets`、`examples`、`docs` があることを確認します。`.git` はコピー対象に含めません。配布版が古い場合に備え、ローカル固有ファイルや既存の作業が消えていないか差分も確認してください。

## 4. ローカル検査と差分確認

Python 3.10以上とGitを用意します。外部パッケージは不要です。

```bash
python -m unittest discover -s tests -v
python tools/check_repository.py
git status --short
git diff --stat
git diff
```

macOS/LinuxでPythonコマンドが `python3` の場合は読み替えます。画像や素材の公開権限、事実関係、外部URLの到達性、業務効果は、これらの自動検査では保証されません。とくに画像・スクリーンショットの公開・改変・再配布条件を[第三者素材一覧](THIRD_PARTY_NOTICES.md)で確認し、条件未確認の素材は公開前に外すか、権利確認を完了してください。

## 5. ブランチをPush

既存の `main` に直接変更を入れる代わりに、レビュー用ブランチを作り、PushしてPull Requestで確認する方法を推奨します。

```bash
git switch -c docs/gradeup-20261202
git add README.md VISION.md PROJECT_FACTS.md STATUS.md docs evidence assets examples tests LOCAL-GITHUB-PUBLISH-JA.md THIRD_PARTY_NOTICES.md PUBLISH.md FILES.sha256
git diff --cached --stat
git diff --cached
git commit -m "Upgrade Sui-Ten repository materials"
git push -u origin docs/gradeup-20261202
```

Push後にGitHubでPull Requestを作成し、差分・画像表示・リンク・ライセンスを確認してから `main` へ反映します。`git push --force` は使わないでください。

## 既存ローカルフォルダを丸ごと置き換える場合

丸ごと置き換える前に、既存フォルダのバックアップを作成してください。GitHubのリポジトリ管理下では、`.git` を保持した作業コピーへ配布版のファイルをコピーし、削除・上書き対象を `git status` と `git diff` で確認します。コピーだけで済ませ、GitHub上の既存ファイルを一括削除する処理や履歴の置き換えは実行しません。

[READMEへ戻る](README.md) · [公開上の注意](PUBLISH.md)
