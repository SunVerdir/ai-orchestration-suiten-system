<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# v4 Operating Hub｜比較の質を、研究の単位へ

**状態：v4.0.0 released／対象ブランチ：`main`／論文基準版：v3.0（DOI: 10.5281/zenodo.25113831）**

このフォルダは、AIoSを「構想の説明」から「反証可能な研究プログラム」へ移すための運用ハブである。ルートの[README](../README.md)と[VISION](../VISION.md)が全体の入口と思想を担い、ここでは論文対応、アーキテクチャ、評価、WBS、ローカル設置を扱う。

> **v4は、モデルを増やす版ではない。一致を証拠にせず、差異を検証の問いへ変え、棄却条件を先に置く版である。**

---

## 1. 最初に読む順序

| 順序 | 文書 | 読む目的 | 読了後にできること |
|---|---|---|---|
| 1 | [ARCHITECTURE](ARCHITECTURE.md) | v4の6層と既存資産の対応を知る | どの文書が何の正本か判断できる |
| 2 | [PAPER_ALIGNMENT](PAPER_ALIGNMENT.md) | 論文の主張とrepo資産を対応づける | 論文のどこをrepoで支えるか説明できる |
| 3 | [CLAIMS_AND_EVIDENCE](CLAIMS_AND_EVIDENCE.md) | 確定・本人報告・設計提案・未検証を分ける | 過大主張を避けて記述できる |
| 4 | [EVALUATION_PROTOCOL](EVALUATION_PROTOCOL.md) | 4条件比較とH1〜H4の運用手順を知る | 評価を事前登録する準備ができる |
| 5 | [WBS](WBS.md) | 作業と受入条件を知る | 進捗をチェックできる |
| 6 | [LOCAL_SETUP_JA](LOCAL_SETUP_JA.md) | Windowsでの新しい作業コピー作成を知る | ローカルで検証・コミットできる |
| 7 | [RELEASE_NOTES](RELEASE_NOTES.md) | v4の変更点とリリース条件を知る | 公開可否を判断できる |

思想と長期ビジョンは[VISION](../VISION.md)、v3.0の詳細な知識ベースは[docs/index.md](../docs/index.md)を参照する。

**キラーコンテンツ：** ルート[README](../README.md)の§4と[VISION](../VISION.md)の§3に、同じ4枚の構想図とYouTube 2本を配置している。図は実装・導入・効果の証拠ではなく、動画も独立評価ではない。

---

## 2. フォルダ構成

```text
v4/
├── README.md                     # このファイル。v4の運用ハブ
├── ARCHITECTURE.md               # 6層アーキテクチャと既存資産の対応
├── FOLDER_DESIGN.md              # 新規フォルダの設計・配置ルール
├── PAPER_ALIGNMENT.md            # 論文の節とrepo資産の対応
├── GLOSSARY.md                   # v4の用語集
├── CLAIMS_AND_EVIDENCE.md        # 主張の状態管理
├── EVALUATION_PROTOCOL.md        # 4条件比較の運用プロトコル
├── WBS.md                        # 作業分解・受入条件・チェックリスト
├── LOCAL_SETUP_JA.md             # Windows PowerShellでの設置・反映
├── RELEASE_NOTES.md              # v4の変更点・版対応・未完了事項
├── paper/
│   └── README.md                 # 論文メタデータと参照先
└── evaluation/
    └── templates/
        ├── run_log.csv           # 試行ログの最小列
        ├── decision_record.md    # 採否・理由の記録テンプレート
        └── negative_case.md      # 失敗・ニアミスの記録テンプレート
```

各ファイルの役割と配置ルールは[FOLDER_DESIGN](FOLDER_DESIGN.md)に定める。

---

## 3. 情報の正本（source of truth）

v4では、同じ情報を複数箇所に書き写さず、**正本を一つに決めて他はリンクする**。

| 情報 | 正本 | 補助・履歴 |
|---|---|---|
| AIoSの定義・目的 | 論文v3.0、ルート[README](../README.md) | [GLOSSARY](GLOSSARY.md) |
| 長期ビジョン・価値観 | ルート[VISION](../VISION.md) | `docs/overview.md` |
| 評価仮説・棄却条件 | [PREREGISTRATION](../PREREGISTRATION.md) | [EVALUATION_PROTOCOL](EVALUATION_PROTOCOL.md) |
| 実装・実証の現在地 | [STATUS](../STATUS.md) | [CLAIMS_AND_EVIDENCE](CLAIMS_AND_EVIDENCE.md) |
| 主張と公開参照 | [evidence/claims.csv](../evidence/claims.csv) | [CLAIMS_AND_EVIDENCE](CLAIMS_AND_EVIDENCE.md) |
| 主体・体制 | [PROJECT_FACTS](../PROJECT_FACTS.md) | ルート[README](../README.md) |
| リリース同一性 | [RELEASE_NOTES](RELEASE_NOTES.md) | `CITATION.cff`、`.zenodo.json`、`FILES.sha256` |
| 論文メタデータ | [paper/README](paper/README.md) | [VERSION_MAP](../docs/VERSION_MAP.md) |

正本同士が衝突した場合は、**論文の確定記述 → PREREGISTRATION → STATUS/evidence → v3 docs → その他の順**で確認する。ただし、論文の数値・主張も、一次資料や独立評価に代わるものではない。

---

## 4. v4の受入条件

v4の文書変更は、次を満たしたときに受入とする。

- [x] ルートREADMEとVISIONが、v3.0の単なる追記ではなく、v4の目的に合わせて再設計されている。
- [x] 新規フォルダ`v4/`が、論文対応・評価・WBS・ローカル設置の入口を持つ。
- [x] 既存の`docs/`、`examples/`、`tests/`、`evidence/`、`PREREGISTRATION.md`、`STATUS.md`、`PROJECT_FACTS.md`へのリンクが切れていない。
- [x] AINP、4条件比較、H1〜H4、Level 1〜3、9.9倍の留保が、論文と整合する形で記載されている。
- [x] 確定DOI、ORCID、Wikidata、SWHIDの意味が正確に区別されている。
- [x] README §4とVISION §3に、4枚のキラー図とYouTube 2本が、構想・未検証の注記付きで配置されている。
- [x] ローカルPCの新規フォルダ設置、`git status`／`git diff`、コミット、pushの手順がある。
- [x] サンドボックスで全テスト（55件）とリンク検査が通過する。
- [x] `main`へマージ済み（PR #5、`0f4e6ba`、PR #6、`4826375`）。v4.0.0タグは`254ceb7`。GitHub Actionsも成功している。

未完了項目は[WBS](WBS.md)で管理する。

---

## 5. v4がまだやらないこと

- 外部AI APIを呼び出すランタイムの実装。
- 実データ・個人情報・機微情報の処理。
- 永続監査ログ、アクセス制御、削除制御の実装。
- 4条件比較の本実施。
- フィールド導入、自治体連携、源内接続。
- v4.1以降の版DOI取得、SWH保存要求。

これらはLevel 2以降、または評価実施後の課題である。**文書の準備を、実装・実証の完了と呼ばない。**

---

[ルートREADME](../README.md) · [VISION](../VISION.md) · [論文DOI](https://doi.org/10.5281/zenodo.25113831) · [ソフトウェアv4.0.0版DOI](https://doi.org/10.5281/zenodo.25122316) · [ソフトウェアConcept DOI](https://doi.org/10.5281/zenodo.25113321)
