<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# v4 Architecture｜6層の研究運用アーキテクチャ

**状態：設計提案。完成したソフトウェアスタックではない。**

v4のアーキテクチャは、コードだけを指さない。**リリース同一性、人間のガバナンス、ワークフロー、証拠、評価、学習**を一つの研究単位として扱う。これにより、「どの版の、どの主張を、どの証拠で支え、どこで棄却するか」を追跡できるようにする。

---

## 1. 全体像

```mermaid
flowchart TB
  subgraph L0["L0 リリース同一性"]
    A["DOI / commit / tag / SHA256 / SWHID"]
  end
  subgraph L1["L1 人間ガバナンス"]
    B["目的・権限・同意・停止・説明責任"]
  end
  subgraph L2["L2 ワークフロー"]
    C["六段階の萃点"]
  end
  subgraph L3["L3 証拠"]
    D["原典・出典・判断理由・失敗"]
  end
  subgraph L4["L4 評価"]
    E["4条件 / H1〜H4 / 盲検 / TCO / 負荷"]
  end
  subgraph L5["L5 学習"]
    F["記録・再検討・次の問い"]
  end
  A --> B --> C --> D --> E --> F
  F -.-> B
  C -.-> D
  E -.-> A
```

**読み方**：L0からL5へ一方通行で進むのではなく、評価（L4）がリリース同一性（L0）を更新し、学習（L5）がガバナンス（L1）へ戻る。ただし、学習の自動化はLevel 3の課題であり、現行教材はメモリ内1件の記録しか作らない。

---

## 2. 6層の定義

| 層 | 目的 | 入力 | 出力 | 現行の実装・文書 | 現行の限界 |
|---|---|---|---|---|---|
| L0 リリース同一性 | 版と成果物を特定する | DOI、commit、tag、PDF、checksum | 引用可能なリリース | `CITATION.cff`、`.zenodo.json`、`docs/VERSION_MAP.md` | v4.0.0の版DOI・SWHIDは未取得（Concept DOIは既存） |
| L1 人間ガバナンス | 誰が何を決めるかを定める | 目的、権限、同意、リスク | 停止可能な意思決定 | `SECURITY.md`、`PREREGISTRATION.md` | 実運用の権限設計は未実施 |
| L2 ワークフロー | 比較と判断の手順を定める | 課題、資料、評価基準 | 比較・採否・試作 | `docs/orchestration-flow.md`、`examples/` | 自由文比較・外部AI実行は未実装 |
| L3 証拠 | 主張と根拠を結びつける | 一次資料、出典、判断理由 | 追跡可能な主張 | `evidence/claims.csv`、`v4/CLAIMS_AND_EVIDENCE.md` | 証拠の自動検証・監査は未実装 |
| L4 評価 | 効果と害を棄却可能に測る | 事前登録、割付、評価基準 | 推定値、失敗事例、採否 | `PREREGISTRATION.md`、`v4/EVALUATION_PROTOCOL.md` | 4条件比較は未実施 |
| L5 学習 | 次の問いへ引き継ぐ | 記録、フィードバック、失敗 | 改善された問い・設計 | `feedback/`、`v4/WBS.md` | 永続記録・自動再利用は未実装 |

---

## 3. 既存資産のv4対応表

「捨てない。ただし、役割を言い直す。」これがv4の移行原則である。既存ファイルは削除せず、v4での位置づけを明示する。

| 既存資産 | v3.0での役割 | v4での位置づけ | 扱い |
|---|---|---|---|
| `README.md` | 全体入口、構想・教材・限界の説明 | v4の研究運用入口 | **全面刷新** |
| `VISION.md` | 開発背景、志、生産性向上の理由 | 長期ビジョンと検証倫理 | **全面刷新** |
| `docs/architecture.md` | 二つのオーケストレーターの構成 | v3の詳細設計。v4の6層と接続 | 保持。v4からリンク |
| `docs/system-boundary.md` | 実装済み／未実装の境界 | Level 1の実装境界の正本 | 保持。v4評価の前提 |
| `docs/evaluation-protocol.md` | 評価の初期案 | 実務向けの補助プロトコル | 保持。v4プロトコルと相互リンク |
| `docs/orchestration-flow.md` | 六段階フローの詳細 | ワークフローの説明資料 | 保持 |
| `docs/core-competence.md` | 五つの能力、人の理由ゲート | 人間中心設計の基礎 | 保持 |
| `docs/roadmap.md` | 検証ロードマップ | Level 1〜3の歴史的経緯 | 保持。v4で再整理 |
| `docs/policy-prototype-portfolio.md` | 子ども食堂DAO等の政策構想 | 政策プロトタイプの題材 | 保持。効果の証拠ではない |
| `docs/glossary.md` | v3の用語集 | v3用語の参照 | 保持。v4用語は`v4/GLOSSARY.md` |
| `docs/VERSION_MAP.md` | v3.0の版・DOI・ハッシュ対応 | リリース同一性の履歴 | 保持。v4で追記予定 |
| `PREREGISTRATION.md` | H1〜H4、4条件、棄却条件のテンプレート | 評価の正本 | 保持。v4で運用詳細を追加 |
| `STATUS.md` | 実装・実証の現在地 | 現在地の正本 | 保持。v4で更新予定 |
| `PROJECT_FACTS.md` | 主体・体制・確定情報 | 主体情報の正本 | 保持。v4で更新予定 |
| `evidence/claims.csv` | 主張と確認状態の索引 | 主張台帳の正本 | 保持。v4で接続 |
| `evidence/productivity-scenario.md` | 9.9倍の計算前提と限界 | シナリオの正本 | 保持。効果主張から分離 |
| `examples/` | オフライン教材 | Level 1 baseline | 保持。変更しない |
| `tests/` | 55件のテスト | 教材コードの挙動確認 | 保持。変更しない |
| `scripts/` | 公開補助 | ローカル設置・公開の補助 | 保持。v4手順と接続 |
| `assets/` | 図版・画面 | コミュニケーション素材 | 保持。効果の証拠ではない |
| `demo/` | 動画・デモ素材 | 説明素材 | 保持。独立検証ではない |
| `feedback/` | 意見の受付 | 地域・研究者との接続 | 保持。v4で導線を追加 |
| `resources/` | 公開資源 | 参照資料 | 保持 |
| `CITATION.cff` / `.zenodo.json` | ソフトウェアv3.0.0のメタデータ | v3リリースの正本 | 保持。v4リリース時に更新 |
| `FILES.sha256` | 主要メタデータのチェックサム | リリース同一性の補助 | 更新対象 |
| `LOCAL-GITHUB-PUBLISH-JA.md` | 既存のローカル反映手順 | v3の公開手順 | 保持。v4手順は`v4/LOCAL_SETUP_JA.md` |

### 3.1 廃止・削除しないもの

- 旧README、旧VISION、旧docsは、Git履歴とタグに残る。v4では削除ではなく、**「v3.0の記録」として参照可能にする**。
- 旧図版・動画・スクリーンショットは、権利条件と文脈を確認するまで公開を拡大しない。
- 旧テストは、Level 1の回帰テストとして維持する。テスト通過を現場効果の証明に転用しない。

### 3.2 v4で追加するもの

| 新規文書 | 役割 |
|---|---|
| `v4/README.md` | 運用ハブ |
| `v4/ARCHITECTURE.md` | 6層アーキテクチャと既存資産対応 |
| `v4/FOLDER_DESIGN.md` | フォルダ設計・配置ルール |
| `v4/PAPER_ALIGNMENT.md` | 論文の節とrepo資産の対応 |
| `v4/GLOSSARY.md` | v4用語集 |
| `v4/CLAIMS_AND_EVIDENCE.md` | 主張の状態管理 |
| `v4/EVALUATION_PROTOCOL.md` | 4条件比較の運用プロトコル |
| `v4/WBS.md` | 作業分解・受入条件 |
| `v4/LOCAL_SETUP_JA.md` | Windowsでの設置・反映 |
| `v4/RELEASE_NOTES.md` | 変更点・版対応・未完了事項 |
| `v4/paper/README.md` | 論文メタデータ |
| `v4/evaluation/templates/` | 試行ログ・判断記録・失敗記録 |

---

## 4. データと判断の流れ

```mermaid
sequenceDiagram
  participant H as 人（目的・責任）
  participant O as AIオーケストレーター
  participant M as 複数AI
  participant S as 一次資料
  participant R as 記録
  H->>O: 課題・評価基準・停止条件
  O->>M: 比較プロンプト
  M-->>O: 候補出力（一致・相違・欠落）
  O-->>H: 萃点サマリー（証明ではない）
  H->>S: 原典照合
  S-->>H: 確認済み／未確認／反証
  H->>R: 採否・理由・未解決の問い
  R-->>H: 次の問い
```

この図は**設計上の役割**であり、外部AIの自動接続や永続記録の実装を示さない。現行教材は、固定・架空の構造化データをルール比較し、メモリ内に1件の記録を作るだけである。

---

## 5. 設計上の判断ルール

1. **構想と実装を混ぜない。** 「設計した」「実装した」「評価した」「導入した」を別の動詞で記録する。
2. **一致と検証を混ぜない。** 一致は検討順序の手がかり、検証は外部基準との照合である。
3. **平均と萃点を混ぜない。** 相違を平均で消さず、前提・欠落・少数意見を保持する。
4. **効果とシナリオを混ぜない。** 9.9倍は本人概算の所要期間比シナリオであり、効果量ではない。
5. **版と主張を混ぜない。** 主張には、根拠となる版・コミット・DOI・確認日を付ける。
6. **失敗を成功の平均で消さない。** 重大な危害、権限逸脱、同意欠落は、平均値で相殺しない。
7. **自動化を目的化しない。** 手作業、検索のみ、単一AIで十分な課題に、複数AI比較を強制しない。

---

## 6. 変更管理

- ルートREADME／VISIONの変更は、`v4/PAPER_ALIGNMENT.md`と`v4/CLAIMS_AND_EVIDENCE.md`の更新を伴う。
- 評価仮説・主要評価項目・棄却条件の変更は、`PREREGISTRATION.md`の版を上げ、変更理由を記録する。
- 新しい主張を追加する場合は、`evidence/claims.csv`または`v4/CLAIMS_AND_EVIDENCE.md`に状態・根拠・留保を付ける。
- 新しい図版・動画・画面を追加する場合は、`THIRD_PARTY_NOTICES.md`と`LICENSING.md`を確認する。
- リリース時は、`FILES.sha256`、`CITATION.cff`、`.zenodo.json`、`docs/VERSION_MAP.md`、`v4/RELEASE_NOTES.md`を同時に更新する。

---

[README](README.md) · [フォルダ設計](FOLDER_DESIGN.md) · [論文対応](PAPER_ALIGNMENT.md) · [評価](EVALUATION_PROTOCOL.md) · [WBS](WBS.md)
