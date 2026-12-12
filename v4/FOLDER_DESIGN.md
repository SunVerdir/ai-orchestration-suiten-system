<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Folder Design｜v4の新規フォルダ設計

**目的：v4の文書・評価・リリースを、既存のv3.0資産と衝突させずに配置する。**

---

## 1. 設計原則

1. **既存フォルダを壊さない。** `docs/`、`evidence/`、`examples/`、`tests/`は維持し、v4は「上書き」ではなく「役割の再定義」で接続する。
2. **v4の正本を一箇所に集める。** 論文対応、評価、WBS、ローカル設置は`v4/`に置く。
3. **履歴を消さない。** v3.0の文書は残し、v4からリンクする。削除が必要な場合は、別コミットで理由を記録する。
4. **実行可能なものと説明を分ける。** コードは`examples/`、テストは`tests/`、評価設計は`v4/evaluation/`、説明は`docs/`に置く。
5. **機微情報を入れない。** 実データ、個人情報、APIキー、未公開文書、第三者素材の原盤を`v4/`に置かない。

---

## 2. 新規フォルダ構成

```text
v4/
├── README.md
├── ARCHITECTURE.md
├── FOLDER_DESIGN.md
├── PAPER_ALIGNMENT.md
├── GLOSSARY.md
├── CLAIMS_AND_EVIDENCE.md
├── EVALUATION_PROTOCOL.md
├── WBS.md
├── LOCAL_SETUP_JA.md
├── RELEASE_NOTES.md
├── paper/
│   └── README.md
└── evaluation/
    └── templates/
        ├── run_log.csv
        ├── decision_record.md
        └── negative_case.md
```

### 2.1 各サブフォルダの役割

| サブフォルダ | 役割 | 置くもの | 置かないもの |
|---|---|---|---|
| `v4/` 直下 | 運用ハブ、設計、評価、WBS、リリース | 方針・対応表・手順・用語 | 生データ、秘密情報、巨大なバイナリ |
| `v4/paper/` | 論文メタデータと参照 | DOI、版、PDFハッシュ、引用情報 | 論文PDFの重複コピー（Zenodoを正本とする） |
| `v4/evaluation/` | 評価の運用 | プロトコル、テンプレート、解析計画 | 実施前の結果、架空の測定値 |
| `v4/evaluation/templates/` | 記録の雛形 | CSV、Markdownテンプレート | 個人を特定できる記録、同意なしのデータ |

---

## 3. 命名規則

- 文書は`UPPER_SNAKE_CASE.md`（例：`PAPER_ALIGNMENT.md`）。
- テンプレートは`lower_snake_case.md`または`.csv`（例：`decision_record.md`）。
- 版を含むファイル名は、リリース時のみ`_v4.0.0`を付ける。作業中は付けない。
- 日付は`YYYY-MM-DD`。タイムゾーンはJSTを明記する。
- 主張IDは`V4-C01`、評価IDは`V4-E01`、失敗IDは`V4-N01`のように接頭辞を付ける。
- URLは可能な限りDOIまたは一次資料へリンクし、短縮URLだけに依存しない。

---

## 4. 配置ルール

| 情報の種類 | 置き場 | 例 |
|---|---|---|
| 全体の定義・入口 | ルート`README.md` | AIoSの定義、現在地 |
| 長期ビジョン・価値観 | ルート`VISION.md` | 萃点の思想、Level 1〜3 |
| 論文の節との対応 | `v4/PAPER_ALIGNMENT.md` | §2 AINP → `v4/GLOSSARY.md` |
| 主張の状態 | `v4/CLAIMS_AND_EVIDENCE.md`、`evidence/claims.csv` | 確定・本人報告・未検証 |
| 評価仮説・棄却条件 | `PREREGISTRATION.md`、`v4/EVALUATION_PROTOCOL.md` | H1〜H4、非採用ゲート |
| 試行ログ | `v4/evaluation/templates/run_log.csv` | 条件、時間、品質、TCO |
| 判断理由 | `v4/evaluation/templates/decision_record.md` | 採否、根拠、未解決の問い |
| 失敗・ニアミス | `v4/evaluation/templates/negative_case.md` | 重大度、検知、復旧 |
| 既存の詳細説明 | `docs/` | 六段階フロー、構成、政策構想 |
| コード・テスト | `examples/`、`tests/` | Level 1教材、55件のテスト |
| リリース同一性 | `v4/RELEASE_NOTES.md`、`CITATION.cff`、`.zenodo.json` | DOI、commit、SHA256 |

---

## 5. ローカルPCでのフォルダ設計

Windowsでは、既存の`C:\dev\ai-orchestration-suiten-system-git`を直接上書きせず、**新しい作業コピー**を作る。

```text
C:\dev\
├── ai-orchestration-suiten-system\          # 既存（参照用・触らない）
├── ai-orchestration-suiten-system-git\      # 既存の作業repo（必要ならバックアップ）
├── ai-orchestration-suiten-system-v4\       # 新規。v4のクリーンなclone
└── aios-v4-staging\                         # 新規。ZIP展開・差分確認用
```

- `ai-orchestration-suiten-system-v4`は、`feat/v4-major-update`をcloneした新しい作業コピーである。
- 既存の`-git`フォルダとは履歴を共有するが、作業ディレクトリは分離する。
- 既存フォルダに未コミット変更がある場合は、先に`git status`で確認し、必要なら`git stash`または別ブランチへ退避する。
- `C:\dev`直下の既存フォルダ名と衝突する場合は、`ai-orchestration-suiten-system-v4-20261212`のように日付を付ける。

具体的なコマンドは[LOCAL_SETUP_JA](LOCAL_SETUP_JA.md)を参照する。

---

## 6. ライフサイクル

| 段階 | フォルダの状態 | 実施すること |
|---|---|---|
| 設計 | `v4/`を作成 | アーキテクチャ、対応表、WBSを作る |
| 文書化 | README/VISIONを刷新 | 論文との整合、リンク検査 |
| 検証 | テスト・リンク・JSONを実行 | `tests/`、`tools/check_repository.py` |
| ローカル設置 | 新規cloneへ反映 | `git status`、`git diff`、コミット |
| 公開 | `feat/v4-major-update`へpush | GitHubで差分確認、PR作成 |
| リリース | タグ・DOI・SWHID | `CITATION.cff`、`.zenodo.json`、`RELEASE_NOTES` |
| 評価 | 4条件比較 | 事前登録、盲検、失敗記録 |
| 保守 | 版更新・再評価 | 変更履歴、再現性、削除 |

---

## 7. 受入チェック

- [x] `v4/`が新規フォルダとして存在する。
- [x] ルートREADMEとVISIONから`v4/`へ導線がある。
- [x] 既存の`docs/`、`evidence/`、`examples/`、`tests/`へのリンクが切れていない。
- [x] `v4/`内の文書に、確定・本人報告・設計提案・未検証の区別がある。
- [x] `tools/check_repository.py`が通過する。
- [ ] ローカルPCの新規フォルダで`git status`がクリーンになる。
- [ ] GitHub上で`feat/v4-major-update`の差分が確認できる。

---

[README](README.md) · [アーキテクチャ](ARCHITECTURE.md) · [ローカル設置](LOCAL_SETUP_JA.md) · [WBS](WBS.md)
