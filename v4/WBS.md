<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# WBS｜v4刷新の作業分解と受入条件

**基準日：2026-12-12／対象：`main`／状態：v4.0.0 release candidate**

このWBSは、v4の文書刷新、検証、ローカル設置、コミット、push、公開後確認を、依存関係と受入条件つきで管理する。作業を「終わったつもり」にしないため、**成果物・受入条件・証拠**をセットで記録する。

> 以下のM0、P0-01、P5-01、P7-01等にある`feat/v4-major-update`は、v4開発時の履歴である。v4.0.0の正本は`main`（`0f4e6ba`）であり、新規作業は`main`からブランチを切る。

---

## 1. マイルストーン

| ID | マイルストーン | 成果物 | 受入条件 | 状態 |
|---|---|---|---|---|
| M0 | ベースライン固定 | `feat/v4-major-update`のclone | `b71aae3`を確認 | 完了 |
| M1 | 論文・既存資産の棚卸し | 対応表、主張台帳 | 論文§1〜§9とrepo資産が対応 | 完了 |
| M2 | ルート文書の刷新 | 新README、新VISION、4図、YouTube 2本 | v3の追記ではなく、v4の目的で再設計。キラーコンテンツを両文書に配置 | 完了 |
| M3 | v4フォルダの設計 | `v4/`一式 | 論文対応、評価、WBS、ローカル設置が揃う | 完了 |
| M4 | 技術検証 | テスト、リンク、JSONのログ | 55件テスト、リンク検査、JSON検査が通過 | 完了 |
| M5 | ローカル設置 | 新規clone、差分確認 | `C:\dev\ai-orchestration-suiten-system-git`を`main`へ更新し、`git status`クリーン | 完了 |
| M6 | コミット | コミットハッシュ | 変更ファイルが意図どおり | 完了（`273a763`、`f4dfaf5`） |
| M7 | push | `main` | PR #5をマージし、GitHub上で差分確認 | 完了（`0f4e6ba`） |
| M8 | 公開後確認 | 検証ログ | CI、リンク、表示、SWHID注記を確認 | 一部完了（CI・表示は確認済み。SWHIDは未実施） |
| M9 | v4リリース | タグ、DOI、SWHID | `release/v4.0.0`でメタデータを最終化 | 進行中（タグ・DOI・SWHIDは未実施） |

---

## 2. 作業パッケージ

### P0 ベースライン固定

| ID | 作業 | 成果物 | 受入条件 | 状態 |
|---|---|---|---|---|
| P0-01 | リポジトリをclone | 作業ツリー | `feat/v4-major-update`、`b71aae3`（履歴） | 完了 |
| P0-02 | 既存ツリーを棚卸し | ファイル一覧 | `docs/`、`evidence/`、`tests/`等を確認 | 完了 |
| P0-03 | 既存README/VISIONを精読 | 要約 | v3の主張・留保を把握 | 完了 |
| P0-04 | SWHIDを照合 | 注記 | `dd7ac8`がv3.0.0ツリー、`b9fabf`がZenodo梱包と確認 | 完了 |

### P1 論文・既存資産の対応

| ID | 作業 | 成果物 | 受入条件 | 状態 |
|---|---|---|---|---|
| P1-01 | 論文の節・用語を抽出 | メモ | 定義、AINP、4条件、H1〜H4、Level 1〜3 | 完了 |
| P1-02 | 既存docsの役割を整理 | 対応表 | 全docsの見出しと役割 | 完了 |
| P1-03 | 既存evidenceを整理 | 主張台帳 | 25件の主張とv4主張の接続 | 完了 |
| P1-04 | 論文対応表を作成 | `v4/PAPER_ALIGNMENT.md` | 論文§1〜§9とrepo資産の対応 | 完了 |

### P2 ルート文書の刷新

| ID | 作業 | 成果物 | 受入条件 | 状態 |
|---|---|---|---|---|
| P2-01 | v4 READMEを執筆 | `README.md` | 定義、4条件、現在地、repo案内、引用 | 完了 |
| P2-02 | v4 VISIONを執筆 | `VISION.md` | 五つの信念、Level 1〜3、ガバナンス | 完了 |
| P2-03 | コア宣言を保持 | README/VISION | `tools/check_repository.py`のCORE条件 | 完了 |
| P2-04 | リンクを設計 | README/VISION | `v4/`、`docs/`、`evidence/`への導線 | 完了 |
| P2-05 | キラーコンテンツを配置 | README §4、VISION §3 | 4図とYouTube 2本が両文書にあり、構想・未検証の注記付き | 完了 |

### P3 v4フォルダの設計

| ID | 作業 | 成果物 | 受入条件 | 状態 |
|---|---|---|---|---|
| P3-01 | 運用ハブ | `v4/README.md` | 読む順序、正本、受入条件 | 完了 |
| P3-02 | アーキテクチャ | `v4/ARCHITECTURE.md` | 6層、既存資産対応、変更管理 | 完了 |
| P3-03 | フォルダ設計 | `v4/FOLDER_DESIGN.md` | 構成、命名、配置、ローカル設計 | 完了 |
| P3-04 | 用語集 | `v4/GLOSSARY.md` | 中核用語、誤解、使わない表現 | 完了 |
| P3-05 | 主張台帳 | `v4/CLAIMS_AND_EVIDENCE.md` | 状態区分、V4-C01〜C18、禁止表現 | 完了 |
| P3-06 | 評価プロトコル | `v4/EVALUATION_PROTOCOL.md` | 4条件、H1〜H4、TCO、失敗、倫理 | 完了 |
| P3-07 | 論文パッケージ | `v4/paper/README.md` | DOI、版、PDFハッシュ、引用 | 完了 |
| P3-08 | 評価テンプレート | `v4/evaluation/templates/` | CSV、判断記録、失敗記録 | 完了 |
| P3-09 | リリースノート | `v4/RELEASE_NOTES.md` | 変更点、版対応、未完了事項 | 完了 |
| P3-10 | ローカル設置手順 | `v4/LOCAL_SETUP_JA.md` | PowerShell、clone、差分、commit、push | 完了 |

### P4 技術検証

| ID | 作業 | コマンド | 受入条件 | 状態 |
|---|---|---|---|---|
| P4-01 | 単体テスト | `python3 -m unittest discover -s tests -v` | 55件通過 | 完了（55件 OK） |
| P4-02 | リンク・CSV・JSON検査 | `python3 tools/check_repository.py` | エラー0 | 完了（OK） |
| P4-03 | JSONスモーク | `python3 examples/suiten_flow_tutorial.py --json \| python3 -m json.tool` | JSONとして妥当 | 完了（OK） |
| P4-04 | 末尾改行検査 | `tools/check_repository.py` | 全対象ファイルに末尾改行 | 完了（既存2ファイルを補正） |
| P4-05 | 差分レビュー | `git diff --stat`、`git diff --check` | 意図しない変更なし | 完了（OK） |
| P4-06 | 図版・動画リンク検査 | 画像パス、YouTubeサムネイルURL、リンク先 | 4図が存在し、2動画のサムネイルと再生URLが解決 | 完了 |

### P5 ローカル設置

| ID | 作業 | コマンド | 受入条件 | 状態 |
|---|---|---|---|---|
| P5-01 | 新規フォルダ作成 | `git clone --branch main ... C:\dev\ai-orchestration-suiten-system-v4` | 既存フォルダと衝突しない | 完了（`main`で確認） |
| P5-02 | 最新化 | `git fetch origin`、`git switch`、`git pull --ff-only` | 先頭が一致 | 完了 |
| P5-03 | ステージング適用（必要時） | `robocopy` | `.git`を上書きしない | 完了（完全版ZIPで検証） |
| P5-04 | 差分確認 | `git status --short`、`git diff --stat` | 意図したファイルのみ | 完了 |
| P5-05 | テスト | ローカルPython | 55件通過 | 完了 |
| P5-06 | リンク検査 | ローカルPython | エラー0 | 完了 |

### P6 コミット

| ID | 作業 | コマンド | 受入条件 | 状態 |
|---|---|---|---|---|
| P6-01 | 変更を確認 | `git diff -- README.md VISION.md v4` | 内容が最終稿 | 完了 |
| P6-02 | ステージ | `git add README.md VISION.md v4` | 意図したファイルのみ | 完了 |
| P6-03 | コミット | `git commit -m "feat(v4): align repository with AIoS working paper"` | コミット作成 | 完了（`273a763`、`f4dfaf5`） |
| P6-04 | ハッシュ確認 | `git log -1 --oneline` | ハッシュを記録 | 完了 |

### P7 push・公開後確認

| ID | 作業 | コマンド | 受入条件 | 状態 |
|---|---|---|---|---|
| P7-01 | push | `git push origin feat/v4-major-update` | リモートが更新 | 完了（PR #5を`main`へマージ） |
| P7-02 | リモート確認 | `git status`、`git branch -vv` | ahead/behindなし | 完了 |
| P7-03 | GitHub差分確認 | ブラウザまたは`gh pr view` | 変更ファイルが一致 | 完了 |
| P7-04 | CI確認 | GitHub Actions | テスト・リンク・JSONが通過 | 完了（run 48964308486） |
| P7-05 | 表示確認 | GitHub上でREADME/VISION | 4図、YouTubeサムネイル2本、表、リンクが表示 | 完了 |
| P7-06 | SWHID注記確認 | `v4/RELEASE_NOTES.md` | v4.0.0未アーカイブと明記 | 完了 |

### P8 評価（将来）

| ID | 作業 | 成果物 | 受入条件 | 状態 |
|---|---|---|---|---|
| P8-01 | 予備調査 | 手順・課題等価性・時間記録 | 有効性試験として報告しない | 将来 |
| P8-02 | 事前登録 | OSF等または`PREREGISTRATION.md` | 日時・版・仮説・解析計画 | 将来 |
| P8-03 | 倫理審査 | 承認記録 | 参加者研究の要件 | 将来 |
| P8-04 | 本調査 | 4条件比較 | 盲検・TCO・失敗記録 | 将来 |
| P8-05 | 解析・公開 | コード・ルーブリック・結果 | 再現可能、個人情報保護 | 将来 |

---

## 3. Definition of Done

v4の文書刷新は、次を満たしたときに完了とする。

- [x] ルートREADMEとVISIONが、v4の目的に沿って再設計されている。
- [x] `v4/`に、アーキテクチャ、論文対応、用語、主張台帳、評価、WBS、ローカル設置、リリースノートがある。
- [x] 既存資産の役割が対応表で説明されている。
- [x] 確定・本人報告・設計提案・未検証が区別されている。
- [x] DOI、ORCID、Wikidata、SWHIDの意味が正確である。
- [x] 4条件、H1〜H4、棄却条件が論文と整合する。
- [x] README §4とVISION §3に、4図とYouTube 2本が注記付きで配置されている。
- [x] テスト、リンク検査、JSON検査が通過する。
- [x] ローカルPCの新規フォルダで`git status`がクリーンになる。
- [x] コミットが作成され、`main`へマージされる（PR #5）。
- [x] GitHub上で差分とCIが確認できる。

---

## 4. リスクとブロッカー

| リスク | 影響 | 対策 | 状態 |
|---|---|---|---|
| GitHub connectorが未設定 | pushできない | connectorを有効化するか、ユーザーがローカルでpush | 解決済み（push/PRは成功。About設定変更は別権限） |
| リンク切れ | CI失敗 | `tools/check_repository.py`で検出 | 監視 |
| 末尾改行なし | 検査失敗 | 全ファイルに改行を付与 | 監視 |
| CSV列数不一致 | 検査失敗 | テンプレートの列数を固定 | 監視 |
| SWHIDの誤用 | 過大主張 | v3.0.0アーカイブと明記 | 対応済み |
| v4.0.0版DOIの先取り | 引用混乱 | Concept DOIを使用し、版DOIはリリース後に付与 | 対応済み |
| 既存フォルダの上書き | データ損失 | 新規clone、`robocopy`前にバックアップ | 手順化 |
| YouTubeサムネイルの外部依存 | 画像が表示されない | 直接URLも併記し、公開ページへのリンクを維持 | 監視 |

---

## 5. 次のアクション

1. `release/v4.0.0`のメタデータPRをレビューし、`main`へマージする。
2. `v4.0.0`タグとGitHub Releaseを作成する。
3. Zenodo版DOIを確認し、`docs/VERSION_MAP.md`へ追記する。
4. Software Heritageへ保存要求し、SWHIDを確認する。
5. README/VISIONの4図・YouTube 2本の表示を最終確認する。
6. v4.1以降の評価計画を開始する。

---

[README](README.md) · [アーキテクチャ](ARCHITECTURE.md) · [ローカル設置](LOCAL_SETUP_JA.md) · [リリースノート](RELEASE_NOTES.md)
