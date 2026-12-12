<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Local Setup JA｜Windowsでv4.0.0の新しい作業コピーを作る

**対象：Windows 10/11、PowerShell 5.1以上、Git for Windows、Python 3.10以上**  
**新しい作業フォルダ：`C:\dev\ai-orchestration-suiten-system-v4`**  
**ブランチ：`main`**

この手順は、既存の`C:\dev\ai-orchestration-suiten-system-git`を直接上書きしない。新しいフォルダにcloneするか、**完全版ZIPでフォルダごと一括差し替える**。どちらの場合も、旧フォルダのバックアップ、`git status`、テスト、リンク検査を経てから、変更がある場合のみレビュー用ブランチへpushする。

---

## 0. 事前確認

PowerShellを開き、次を確認する。

```powershell
$ErrorActionPreference = "Stop"

git --version
python --version

$Existing = "C:\dev\ai-orchestration-suiten-system-git"
if (Test-Path $Existing) {
    Write-Host "既存repoがあります。未コミット変更を確認してください。"
    git -C $Existing status --short
    git -C $Existing branch --show-current
}
```

既存repoに未コミット変更がある場合は、先にバックアップまたは`git stash`を行う。**既存フォルダを削除しない。**

---

## 1. 新しい作業フォルダを確認する

```powershell
$Target = "C:\dev\ai-orchestration-suiten-system-v4"

if (Test-Path $Target) {
    throw "既に $Target が存在します。別のフォルダ名（例：ai-orchestration-suiten-system-v4-20261212）を指定してください。"
}

New-Item -ItemType Directory -Path "C:\dev" -Force | Out-Null
```

既存の`C:\dev`直下には、`ai-orchestration-suiten-system`、`ai-orchestration-suiten-system-git`、`atsunari-sugano`、`atsunari-sugano-skill`、`physical-ai-trust-world`、`zenodo`、`更新アーカイブ`、`robocopy-log`等がある。`ai-orchestration-suiten-system-v4`はこれらと衝突しない。

---

## 2. `main`をcloneする

```powershell
$Repo = "https://github.com/SunVerdir/ai-orchestration-suiten-system.git"

git clone --branch main --single-branch $Repo $Target
Set-Location $Target

git log -1 --oneline
git status --short
```

`git status --short`が空なら、クリーンな作業コピーができている。

---

## 3. 最新のリモートに追従する

```powershell
git fetch origin
git switch main
git pull --ff-only origin main
```

`--ff-only`は、予期しないマージコミットを防ぐためである。fast-forwardできない場合は、ローカル変更を確認し、勝手にマージしない。

---

## 4. v4が`main`へマージ済みの場合

この手順が最も安全で簡単である。v4が`main`へマージ済みなら、ローカルはcloneするだけでよい。

```powershell
git log --oneline -8
git status
```

`README.md`、`VISION.md`、`v4/`が表示されることを確認する。

```powershell
Get-ChildItem .\v4
Get-Content .\v4\README.md -TotalCount 20
```

これで完了である。追加のコピーやコミットは不要。

---

## フォルダごと一括差し替える（完全版ZIP、推奨）

部分的なコピーではなく、**リポジトリ全体を一つのフォルダとして置き換える**場合は、配布パッケージの`aios-v4-full-<commit>.zip`を使う。このZIPには、`.git`、`README.md`、`VISION.md`、`v4/`、`docs/`、`examples/`、`tests/`、`assets/`、`evidence/`等、リポジトリ全体が含まれる。

> **注意：** 旧フォルダに未コミット変更がある場合は、必ず先にバックアップする。ZIPは旧フォルダを自動削除しない。展開先を確認してから置き換える。

### 1. 旧フォルダをバックアップする

```powershell
$Old = "C:\dev\ai-orchestration-suiten-system-git"
$Stamp = Get-Date -Format "yyyyMMdd-HHmmss"
$Backup = "$Old.bak-$Stamp"

if (Test-Path $Old) {
    Rename-Item -Path $Old -NewName (Split-Path $Backup -Leaf)
    Write-Host "旧フォルダを $Backup に退避しました。"
}
```

### 2. 完全版ZIPを`C:\dev`へ展開する

```powershell
$Zip = "C:\dev\aios-v4-full-<commit>.zip"

if (-not (Test-Path $Zip)) {
    throw "完全版ZIPが見つかりません: $Zip"
}

Expand-Archive -Path $Zip -DestinationPath "C:\dev" -Force
```

ZIPのルートには、`ai-orchestration-suiten-system-git`フォルダが含まれる。展開後、次のフォルダができる。

```text
C:\dev\ai-orchestration-suiten-system-git\
```

### 3. コミットと作業ツリーを確認する

```powershell
Set-Location "C:\dev\ai-orchestration-suiten-system-git"

git log -1 --format="%H%n%h %s"
git status --short
git branch --show-current
```

`main`ブランチで、作業ツリーがクリーンであることを確認する。

### 4. テストとリンク検査を再実行する

```powershell
python -m unittest discover -s tests -v
python tools/check_repository.py
python examples/suiten_flow_tutorial.py --json | python -m json.tool > $null
```

55件のテスト、リンク・CSV・JSON検査、JSONスモークが通過したら、変更がある場合のみ作業ブランチを作成してpushする。

```powershell
git switch -c docs/v4-local-check
git push -u origin docs/v4-local-check
```

### 5. 表示を確認する

```text
https://github.com/SunVerdir/ai-orchestration-suiten-system/tree/main
```

- README §4に4枚の図とYouTube 2本が表示される。
- VISION §3に同じ4枚の図とYouTube 2本が表示される。
- 図をクリックすると画像が拡大され、動画サムネイルをクリックするとYouTubeが開く。
- 図・動画の注記に、構想・未検証であることが明記されている。

---

## 5. サンドボックスからpushできない場合：ステージングZIPを適用する

サンドボックスからpushできない場合は、`aios-v4-staging.zip`を`C:\dev`へ置き、次の手順で適用する。

```powershell
$Zip = "C:\dev\aios-v4-staging.zip"
$Stage = "C:\dev\aios-v4-staging"

if (-not (Test-Path $Zip)) {
    throw "ステージングZIPが見つかりません: $Zip"
}

if (Test-Path $Stage) {
    Remove-Item $Stage -Recurse -Force
}

Expand-Archive -Path $Zip -DestinationPath $Stage -Force
Get-ChildItem $Stage
```

`$Stage`には、`README.md`、`VISION.md`、`v4/`が展開される。`.git`は含まれない。

```powershell
Set-Location $Target

robocopy $Stage $Target /E /XD .git /NFL /NDL /R:2 /W:2

if ($LASTEXITCODE -ge 8) {
    throw "robocopyが失敗しました。終了コード: $LASTEXITCODE"
}

Write-Host "robocopy完了（終了コード $LASTEXITCODE）。0〜7は成功です。"
```

**注意**：`robocopy`は`.git`を上書きしないよう`/XD .git`を付ける。`Copy-Item -Recurse`で丸ごとコピーしない。

---

## 6. 差分を確認する

```powershell
git status --short
git diff --stat
git diff --check
```

`git diff --check`は、空白エラーや末尾改行の欠落を検出する。次に、主要ファイルの差分を目視する。

```powershell
git diff -- README.md VISION.md
git diff -- v4
```

**確認ポイント**

- [ ] `README.md`と`VISION.md`がv4版になっている。
- [ ] `v4/`に10個以上の文書とテンプレートがある。
- [ ] `docs/`、`examples/`、`tests/`、`evidence/`を削除していない。
- [ ] `.zenodo.json`、`CITATION.cff`を意図せず変更していない。
- [ ] APIキー、個人情報、未公開文書、巨大なバイナリがない。

---

## 7. テストとリンク検査

```powershell
python -m unittest discover -s tests -v
python tools/check_repository.py
python examples/suiten_flow_tutorial.py --json | python -m json.tool > $null
```

- 55件のテストが通過すること。
- リンク検査が「OK」で終わること。
- JSONスモークテストがエラーなしで終わること。

失敗した場合は、コミットせずに原因を記録する。テスト通過は教材コードの挙動確認であり、現場効果の証明ではない。

---

## 8. コミットする

```powershell
git add README.md VISION.md v4
git status --short
git diff --cached --stat
git commit -m "feat(v4): align repository with AIoS working paper"
git log -1 --oneline
```

コミットメッセージは、必要に応じて論文DOIを含める。

```text
feat(v4): align repository with AIoS working paper

- redesign README and VISION for v4
- add v4 architecture, paper alignment, claims, evaluation, WBS, local setup
- keep v3 docs, examples, tests, evidence as historical baseline
- paper: 10.5281/zenodo.25113831
```

---

## 9. 変更がある場合にpushする

```powershell
git switch -c docs/v4-local-check
git push -u origin docs/v4-local-check
```

push後、次を確認する。

```powershell
git status
git branch -vv
git log --oneline -5
```

`ahead`や`behind`が表示されず、`origin`の作業ブランチと同期していることを確認する。

---

## 10. GitHub上で確認する

ブラウザで次を開く。

```text
https://github.com/SunVerdir/ai-orchestration-suiten-system/tree/main
```

確認項目：

- [ ] READMEのタイトルが「AIオーケストレーション萃点システム（AIoS）v4」になっている。
- [ ] VISIONのタイトルが「VISION 2030｜萃点を、日本の知の公共財へ」になっている。
- [ ] `v4/`フォルダが表示される。
- [ ] READMEのDOIバッジ、ORCID、Wikidataリンクが表示される。
- [ ] `v4/PAPER_ALIGNMENT.md`、`v4/EVALUATION_PROTOCOL.md`、`v4/WBS.md`が表示される。
- [ ] GitHub Actionsのチェックが通過する。
- [ ] 差分が意図したファイルだけである。

---

## 10.1 GitHub About（説明・Topics）の更新

リポジトリのルートで、次のPowerShellスクリプトを実行する。説明文とHomepageを更新し、v4向けのTopicsを追加したうえで、更新後の値を表示する。

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\update-github-about.ps1
```

`gh`が未認証の場合は、先に`gh auth login`を実行する。Topicsが20個（GitHubの上限）に達している場合は、追加したいTopicを入れ替える。

---

## 11. ロールバック

push前に問題が見つかった場合、**ローカル変更を捨ててよいと確認できたときだけ**、次のいずれかを行う。

```powershell
# 変更を退避する
git stash push -u -m "v4 work before rollback"

# または、リモートの状態へ戻す（ローカル変更は失われる）
git reset --hard origin/main
```

push後に問題が見つかった場合は、履歴を書き換えず、修正コミットを追加する。**`git push --force`は使わない。**

---

## 12. よくあるエラー

| エラー | 原因 | 対処 |
|---|---|---|
| `destination path already exists` | フォルダが既にある | 別名にする。既存フォルダを削除しない |
| `Authentication failed` | GitHub認証がない | GitHub CLIまたはPATで認証する。PATをrepoに保存しない |
| `non-fast-forward` | リモートが先行 | `git pull --ff-only`で確認。勝手にマージしない |
| `robocopy`終了コード8以上 | コピー失敗 | ログを確認。`/R:2 /W:2`で再試行 |
| リンク検査失敗 | 相対リンク切れ | リンク先のファイル名・階層を確認 |
| テスト失敗 | 環境差・変更の影響 | コミットせず、Python版と差分を記録 |

---

## 13. セキュリティ上の注意

- `.env`、APIキー、トークン、個人情報、未公開文書をコミットしない。
- `git diff`と`git status`を、コミット前に必ず確認する。
- 外部AIの画面キャプチャや第三者素材を追加する場合は、`THIRD_PARTY_NOTICES.md`と`LICENSING.md`を確認する。
- 既存の`C:\dev\ai-orchestration-suiten-system-git`を、`robocopy`のコピー先にしない。
- `git push --force`を使わない。

---

[README](README.md) · [フォルダ設計](FOLDER_DESIGN.md) · [WBS](WBS.md) · [リリースノート](RELEASE_NOTES.md)
