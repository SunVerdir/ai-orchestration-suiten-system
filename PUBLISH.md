<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# 一括制作・GitHub公開の手順

このフォルダは既存の `SunVerdir/ai-orchestration-suiten-system` を更新するための配布用作業フォルダです。この制作作業ではGitHubへのログイン、コミット、Push、設定変更は行っていません。公開前に内容・権利・差分を利用者自身が確認してください。

## 1. ZIPを展開しバックアップする

配布ZIPを展開し、内部にある正規名の `ai-orchestration-suiten-system` フォルダを確認します。既存のローカルGit作業コピーがある場合は、まず別の場所にバックアップを作成し、未コミット変更を保全してください。Gitの `.git` フォルダは残し、配布版から上書きしないでください。

## 2. 既存リポジトリのクローンを用意する

正しいGitクローンがなければ別の場所に作成します。

```bash
git clone https://github.com/SunVerdir/ai-orchestration-suiten-system.git
cd ai-orchestration-suiten-system
git status --short --branch
```

未コミット変更がある場合は、退避またはコミットしてから次へ進んでください。

## 3. 配布版の中身を作業コピーへコピー

展開したフォルダの**中身**をGitクローンのルートへコピーします。新しい二重フォルダを作らず、ルート直下に `README.md`、`VISION.md`、`assets/`、`examples/`、`docs/` 等がある状態にします。Windowsのエクスプローラーでコピーするか、macOS/Linux/Git Bashで例のように実行してください。`SOURCE` は展開場所に置き換えます。

```bash
# 既存Gitクローンのルートにいる状態で
cp -a /path/to/ai-orchestration-suiten-system/. .
```

`.git` は配布版に含めません。コピー後、ローカルだけのファイルや変更が不用意に消えないよう `git status` と差分を確認してください。

## 4. 公開前確認とローカルテスト

Python 3.10以上とGitを用意します。追加パッケージは不要です。

```bash
python -m unittest discover -s tests -v
python tools/check_repository.py
git status --short
git diff --stat
git diff
```

macOS/LinuxでPythonコマンドが `python3` の場合は読み替えてください。自動検査は相対リンク・CSV/JSON・素材の存在・コア宣言等を確認しますが、外部URLの到達性、権利、事実性、業務効果は保証しません。特に、図版・AIサービス画面の公開・改変・再配布条件を[第三者素材一覧](THIRD_PARTY_NOTICES.md)で確認してください。必要な権利が確認できない素材は公開前に削除し、参照箇所とZIPを更新してください。

## 5. ブランチでPushしPull Requestを作る

`main`に直接Pushする代わりに、レビュー用ブランチを作成する方法を推奨します。

```bash
git switch -c docs/gradeup-20261202
git add -A
git diff --cached --stat
git diff --cached
git commit -m "Upgrade Sui-Ten repository materials"
git push -u origin docs/gradeup-20261202
```

ステージ後の差分に不要なファイル、秘密情報、権利未確認の素材が含まれていないことを確認します。Push後、GitHubでPull Requestを作成し、差分・画像表示・リンク・ライセンスを再確認してから既存の `main` へ反映してください。`git push --force` は使わないでください。

## フォルダ全体を置き換える場合

既存フォルダを削除してからコピーする場合は、必ずバックアップを取り、既存リポジトリの履歴を保持したGitクローンで行ってください。`.git` の削除、既存ファイルの一括削除、履歴の置き換えは行わず、`git status` と `git diff` で削除・上書き対象を一つずつ確認します。差分が不明な場合はPushせず、バックアップから復元してください。

[ローカルPCの詳細手順](LOCAL-GITHUB-PUBLISH-JA.md) · [全資料の入口](docs/index.md) · [ライセンス区分](LICENSING.md)
