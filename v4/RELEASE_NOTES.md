<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Release Notes｜v4.0.0

**リリース日：2026-12-12（JST）／状態：released／ブランチ：`main`／タグ：`v4.0.0`**

v4は、AIoSを「構想の説明」から「反証可能な研究プログラム」へ移すための大型アップデートである。ルートREADMEとVISIONを全面刷新し、`v4/`に論文対応、アーキテクチャ、評価、WBS、ローカル設置を追加した。既存の`docs/`、`examples/`、`tests/`、`evidence/`は削除せず、v3.0の歴史的資産として接続する。

> **v4.0.0は2026-12-12に公開した。GitHub Release作成後にZenodo版DOI `10.5281/zenodo.25122316` とSoftware HeritageのSWHIDを確認した。以下の表と注記は、公開後の確定値である。**

---

## 1. ハイライト

| 領域 | 変更 |
|---|---|
| ルートREADME | 「研究プログラムの運用入口」として全面刷新。6層アーキテクチャ、4条件比較、H1〜H4、現在地、SWHID注記を追加 |
| VISION | 「VISION 2030｜萃点を、日本の知の公共財へ」として全面刷新。五つの信念、Level 1〜3、ガバナンスを追加 |
| キラーコンテンツ | README §4とVISION §3に、4枚の構想図とYouTube 2本を配置。図は実装・導入・効果の証拠ではなく、動画も独立評価ではないと注記 |
| 新規`v4/` | 運用ハブ、アーキテクチャ、フォルダ設計、論文対応、用語集、主張台帳、評価、WBS、ローカル設置、リリースノート |
| 論文対応 | 論文v3.0の§1〜§9とrepo資産の対応表、既知の不一致、更新手順を追加 |
| 評価 | 4条件、H1〜H4、主要・副次、TCO、失敗事例、倫理、中止基準、テンプレートを追加 |
| 主張管理 | 確定・本人報告・設計提案・未検証・反証済みの状態区分と、V4-C01〜C20の台帳を追加 |
| ローカル設置 | Windows PowerShellでの新規clone、`robocopy`、`git status`、`git diff`、テスト、commit、push手順を追加 |
| 既存資産 | v3.0のdocs、examples、tests、evidence、PREREGISTRATION、STATUS、PROJECT_FACTSを保持し、v4からリンク |

---

## 2. バージョン対応

| 成果物 | 版 | DOI／識別子 | 状態 |
|---|---|---|---|
| 論文（査読前） | v3.0 | `10.5281/zenodo.25113831` | 公開済み |
| ソフトウェア | v3.0.0 | `10.5281/zenodo.25113322` | 公開済み |
| ソフトウェアConcept DOI | v3系 | `10.5281/zenodo.25113321` | 公開済み |
| リポジトリv4.0.0 | v4.0.0 | タグ `v4.0.0` | 公開済み |
| v4.0.0 版DOI | v4.0.0 | `10.5281/zenodo.25122316` | 公開済み（record 25122316） |
| SWHID v3.0.0 | `swh:1:dir:dd7ac8...` | v3.0.0ツリー（`74cb649`） | 確認済み |
| SWHID v4.0.0 | `swh:1:dir:03ead594...` | v4.0.0タグのツリー（`254ceb7`） | 確認済み |

### 2.1 SWHIDの注記

- `swh:1:dir:dd7ac8af00e2c95e33c8aacbab39c77074b4a8fb` は、v3.0.0リリース時点のツリー（コミット`74cb649`）に対応する。**v4.0.0タグ（`254ceb7`）ではない。**
- Zenodoソフトウェアレコードに表示される `swh:1:dir:b9fabfdd7fab03d800b4841dac5a03847397b813` は、Zenodoが梱包したディレクトリであり、リポジトリのルートツリーではない。
- v4.0.0タグのSWHIDは `swh:1:dir:03ead594fb8997d73396922e1645192912be775d` である。これはタグコミット `254ceb7` のツリーに対応し、タグ後の`main`変更は含まない。リビジョンSWHIDは `swh:1:rev:254ceb78de61616bf732ceea1b99a78633003605`、スナップショットSWHIDは `swh:1:snp:b3e8a714063b17d891df4c5f6ade5078e6d35ec2` である。
- v4.0.0の版DOIは `10.5281/zenodo.25122316` である。Concept DOI `10.5281/zenodo.25113321` は、版をまたぐ引用に使う。

---

## 3. 変更ファイル

### 3.1 v4.0.0で変更

- `README.md`
- `VISION.md`
- `assets/README.md`（4図の掲載箇所とPNG/WebPの関係を更新）
- `.zenodo.json`（v4.0.0のタイトル・説明・キーワード・関連識別子）
- `CITATION.cff`（v4.0.0、Concept DOI、v4.0.0の要旨）
- `PREREGISTRATION.md`（末尾改行の補正）
- `FILES.sha256`（`.zenodo.json`、`CITATION.cff`、`PREREGISTRATION.md`、`docs/VERSION_MAP.md`のチェックサム）
- `docs/VERSION_MAP.md`（v4.0.0のリリース同一性を追加）
- `v4/ARCHITECTURE.md`（L0の版DOI・SWHIDの状態をv4.0.0表記へ更新）
- `v4/CLAIMS_AND_EVIDENCE.md`（DOIの留保をv4.0.0表記へ更新）
- `v4/FOLDER_DESIGN.md`（main cloneとブランチ経由公開へ更新）
- `v4/GLOSSARY.md`（v4.0.0の識別子定義へ更新）
- `v4/LOCAL_SETUP_JA.md`（main clone、ローカル確認ブランチの手順へ更新）
- `v4/PAPER_ALIGNMENT.md`（基準ブランチmain、v4.0.0の先頭へ更新）
- `v4/README.md`（v4.0.0 release candidateへ更新）
- `v4/RELEASE_NOTES.md`（本ファイル。v4.0.0のリリース条件へ更新）
- `v4/WBS.md`（M5/M7/CI/表示確認の完了を反映）
- `v4/paper/README.md`（v3.0.0版DOIの表記を明確化）
- `v4/evaluation/templates/decision_record.md`（版v4.0.0）

### 3.2 v4.0.0で新規追加済み（PR #5）

- `v4/EVALUATION_PROTOCOL.md`
- `v4/evaluation/templates/run_log.csv`
- `v4/evaluation/templates/negative_case.md`

### 3.3 保持（削除しない）

- `docs/`、`evidence/`、`examples/`、`tests/`、`scripts/`、`assets/`、`demo/`、`feedback/`、`resources/`
- `PREREGISTRATION.md`、`STATUS.md`、`PROJECT_FACTS.md`、`CITATION.cff`、`.zenodo.json`、`FILES.sha256`
- `LICENSE`、`LICENSE-DOCS`、`LICENSING.md`、`SECURITY.md`、`THIRD_PARTY_NOTICES.md`

---

## 4. 検証状況

| 検証 | コマンド | 状態 |
|---|---|---|
| 単体テスト | `python3 -m unittest discover -s tests -v` | 通過（55件、2026-12-12） |
| リンク・CSV・JSON検査 | `python3 tools/check_repository.py` | 通過（2026-12-12） |
| JSONスモーク | `python3 examples/suiten_flow_tutorial.py --json \| python3 -m json.tool` | 通過（2026-12-12） |
| 図版・動画リンク | 4図の存在、YouTubeサムネイル2本、再生URL | 確認（2026-12-12） |
| 差分チェック | `git diff --check` | 通過（2026-12-12） |
| メタデータ検証 | `.zenodo.json`のJSON解析、`CITATION.cff`のYAML解析 | 通過（release/v4.0.0） |
| GitHub Actions | `.github/workflows/check.yml` | 成功（`0f4e6ba`、run 48964308486） |

GitHub Actions:

https://github.com/SunVerdir/ai-orchestration-suiten-system/actions/runs/48964308486

---

## 5. 既知の制約・未完了事項

| 項目 | 状態 | 対応 |
|---|---|---|
| v4.0.0 版DOI | 公開済み `10.5281/zenodo.25122316` | 以後のメタデータ修正はv4.0.1等で別途記録 |
| v4.0.0 SWHID | 確認済み `swh:1:dir:03ead594...` | タグ後のmain変更は別リリースで扱う |
| 4条件比較 | 未実施 | 事前登録、倫理審査、予備調査から開始 |
| フィールド導入 | 未実施 | 地域の合意・安全・プライバシー確認後 |
| 源内・フィジカルAI連携 | 未実装 | Level 2以降の課題 |
| 9.9倍の実測 | 未実施 | 同一条件の比較研究で検証 |
| 55件のテスト | コード挙動の確認 | 現場効果の証明に転用しない |
| Zenodo v4.0.0レコード | 公開済み（record 25122316） | メタデータとファイルを確認済み |

---

## 6. リリース条件

v4.0.0の公開時に、次を確認する。

- [x] ルートREADMEとVISIONの最終レビュー。
- [x] `v4/`の全文書のリンク検査。
- [x] 55件のテスト通過。
- [x] `tools/check_repository.py`通過。
- [x] `git diff --check`通過。
- [x] ローカルPCの新規フォルダで`git status`クリーン。
- [x] `main`へマージ（PR #5、`0f4e6ba`、PR #6、`4826375`）。
- [x] GitHub Actions通過。
- [x] GitHub上で差分確認。
- [x] `FILES.sha256`、`CITATION.cff`、`.zenodo.json`、`docs/VERSION_MAP.md`の更新。
- [x] リリースノートの最終化。
- [x] `release/v4.0.0`のPRを`main`へマージ（PR #6、`4826375`）。
- [x] `v4.0.0`タグを作成。
- [x] GitHub Releaseを作成（2026-12-12T11:20:25Z）。
- [x] Zenodo版DOIを確認し、`docs/VERSION_MAP.md`へ追記（`10.5281/zenodo.25122316`）。
- [x] Software Heritageへ保存要求し、SWHIDを確認（`swh:1:dir:03ead594...`）。

**本ファイル更新時点で、v4.0.0の公開後確認は完了している。**

---

## 7. 移行メモ（v3.0 → v4）

1. 旧README/VISIONはGit履歴に残る。v4では、v3.0の記録として参照する。
2. 旧docsは削除しない。v4の6層アーキテクチャと対応づける。
3. `PREREGISTRATION.md`は、v4評価の正本として維持する。
4. `STATUS.md`と`PROJECT_FACTS.md`は、v4の現在地・主体情報として更新する。
5. `CITATION.cff`と`.zenodo.json`は、v4.0.0のリリース情報として更新した。版DOIはRelease作成後に追記する。
6. 9.9倍は、効果主張から切り離し、`evidence/productivity-scenario.md`を正本とする。
7. 新規の主張は、`v4/CLAIMS_AND_EVIDENCE.md`と`evidence/claims.csv`に状態・根拠・留保を付けて追加する。

---

## 8. 次のリリース（v4.1以降）の候補

- 4条件比較の予備調査結果。
- Level 2の公開文書・オープンデータ接続の設計。
- 永続記録・アクセス制御・削除制御の設計。
- 独立評価者による追試。
- 英語版READMEの要約。
- 政策形成・地域AX向けの実践ガイド。

これらは候補であり、実施を約束するものではない。

---

[README](README.md) · [WBS](WBS.md) · [論文対応](PAPER_ALIGNMENT.md) · [論文パッケージ](paper/README.md)
