# 一括制作・GitHub公開の手順

このフォルダは `SunVerdir/ai-orchestration-suiten-system` のリポジトリルート候補です。配布ZIPを展開すると正規名のフォルダが一つ現れます。本制作作業ではGitHubの新規作成・Push・設定変更を実施していません。

## 1. 展開し、入口を確かめる

Windowsの `dev/ai-orchestration-suiten-system` が空なら、ZIP内の同名フォルダの**中身**をそこへコピーしてください。同名フォルダを二重に入れず、直下にREADME・VISION・assetsがある状態にします。`.gitignore` と `.github` も含めます。

既存ファイルがある場合は先に保全し、差分を確認してから置き換えます。既存の `.git`、未コミットの変更、手元で追加した原ログや秘密ファイルを混ぜないでください。

## 2. ローカルで検査する

Python 3.10以上。Windowsでは `python`、環境により `py -3`、Linux/macOSでは `python3` に読み替えられます。追加パッケージ不要です。

```bash
python examples/suiten_flow_tutorial.py
python examples/suiten_flow_tutorial.py --json
python -m unittest discover -s tests -v
python tools/check_repository.py
```

ローカル検査は相対リンク・CSV/JSON・素材の存在・コア宣言の一致などを確認します。外部URLの到達性、権利、事実性、業務効果を保証しません。GitHub Actionsは公開・Push後に同じテストとローカル検査を実行する設定を同梱しており、GitHub上で実行済みという意味ではありません。

## 3. 公開前に内容を選ぶ

| 確認対象 | 確認すること |
|---|---|
| README・VISION | 共通宣言、本人報告・未検証・構想の区別、意図した文言 |
| 動画・画像 | 動画ID9FexVEs6zT0、画像1README・画像2VISION、PNG相対リンク、構想注記 |
| 権利 | 図版の生成・編集履歴と公開・再配布条件。コードMIT・文書CC BYとは別区分 |
| 索引 | 国産モデル使用・研究AEWの実証報告は保持。特定画面のモデル識別問題は個別に表示 |
| 公開範囲 | 提案書原本・内部メモ・APIキー・個人情報・未公開ログが入っていないこと |
| 教材 | 理由必須、架空資料照合申告、実務承認false、メモリ内記録であること |

図版の権利条件を確認できない場合は公開を見合わせるか、図版と参照を外して検査し直してください。YouTube動画はクリック可能なサムネイルから案内します。GitHub README内の直接iframe再生や動画ファイル同梱ではありません。

## 4. 新規Publicリポジトリを公開する場合

GitとGitHub CLI `gh` のインストール・認証、Gitのuser.nameとuser.email設定が必要です。

```powershell
# Windows PowerShell
.\scripts\publish_to_github.ps1
```

```bash
# macOS / Linux / Git Bash
bash scripts/publish_to_github.sh
```

公開先と内容を確認し、`PUBLIC SunVerdir/ai-orchestration-suiten-system` と入力した場合だけ初回コミット・新規Publicリポジトリ作成・Pushへ進みます。同名リポジトリや `.git` がある場合は停止し、上書きしません。公開は利用者が選択する別操作です。

## 5. 同名リポジトリが既にある場合

新規公開スクリプトは使いません。既存リポジトリをcloneした作業コピーで、ブランチを作り、公開候補ファイルをコピーし、テスト・差分・ステージした内容を確認してください。既存履歴を保持し、意図しないファイル削除やforce pushをしません。必要ならPull Requestで差分を確認してから反映します。

```bash
# 既存リポジトリの作業コピーで実行する例
# 未コミット変更を保全してから進めてください。
git status
git switch -c improve-suiten-core
# この制作版の公開ファイルをコピー後、上記のローカル検査を実行
git diff --stat
git diff
```

この例はPushを実行しません。コミット・Push前に、ブランチ名・変更対象・公開先を確認してください。

## About欄の候補（未設定）

Description：`複数AIの違いを問いと人の判断へつなぐ、政策形成の方法論とローカル教材。`

Topics：`ai-orchestration`、`human-in-the-loop`、`policy-formation`、`civic-tech`、`python`。

[全資料の入口](docs/index.md) · [安全と情報管理](SECURITY.md) · [ライセンス区分](LICENSING.md)
