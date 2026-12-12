<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Paper Alignment｜論文v3.0とリポジトリv4の対応

**論文：** 菅野敦也（2026）「AIオーケストレーション萃点システム（AIoS）の設計と実装境界」v3.0  
**DOI：** [10.5281/zenodo.25113831](https://doi.org/10.5281/zenodo.25113831)  
**基準日：** 2026-12-12  
**リポジトリ基準ブランチ：** `main`<br>
**論文が固定する分析コミット：** `27c70c2ca1773c226e69ce4ba4e9fce6a6a2ef19`

この文書は、論文の主張をリポジトリで**どう支え、どこで支えきれていないか**を明示する。論文の要約ではなく、論文とrepoの間の「接続契約」である。

---

## 1. 論文メタデータ

| 項目 | 値 | 確認状態 |
|---|---|---|
| タイトル | AIオーケストレーション萃点システム（AIoS）の設計と実装境界 | 確定 |
| 版 | v3.0（SOTA改訂版） | 確定 |
| 日付 | 2026-12-12 | 確定 |
| ページ数 | 27ページ（A4） | 確定 |
| 本文ライセンス | CC BY 4.0 | 確定 |
| 論文DOI | `10.5281/zenodo.25113831` | 確定 |
| ソフトウェアv3.0.0版DOI | `10.5281/zenodo.25113322` | 確定 |
| ソフトウェアConcept DOI | `10.5281/zenodo.25113321` | 確定 |
| PDF SHA256 | `f228b96927d4c3d1eeb46f43c31c9b25d7f940e55541e261bf507d0d82c80a98` | 確定 |
| 言語 | 日本語主版、英語要旨併記（`ja-JP`） | 確定 |

論文PDFはZenodoを正本とし、リポジトリには重複同梱しない。詳細は[paper/README](paper/README.md)と[docs/VERSION_MAP](../docs/VERSION_MAP.md)を参照。

---

## 2. 論文の節とrepo資産の対応

| 論文の節 | 論文の主張・機能 | repoの対応資産 | v4での扱い | 状態 |
|---|---|---|---|---|
| §1 研究課題 | 日本の資源制約下で、AIアクセスは価格だけでは決まらない | `README.md`、`VISION.md`、`docs/overview.md` | v4 README/VISIONで問題設定を再記述 | 整合 |
| §2.1 定義 | AIoSの定義・目的・適用範囲 | `README.md`、`v4/GLOSSARY.md`、`PROJECT_FACTS.md` | 定義を一字一句レベルで保持 | 整合 |
| §2.2 AINP | 一致は真実性を確立しない。4つの運用要件 | `v4/GLOSSARY.md`、`docs/core-competence.md`、`v4/EVALUATION_PROTOCOL.md` | AINPを評価仮説H3へ接続 | 整合 |
| §2.3 関連研究 | マルチエージェント、人間・AI協働、監督の既存知見 | `docs/references.md`、`resources/` | 論文の文献をrepoの参照先と接続 | 一部。文献の再検証は未実施 |
| §2.4 位置づけ比較 | 単一AI、自動討論、HITL、認知的強制との比較 | `docs/architecture.md`、`v4/ARCHITECTURE.md` | 6層アーキテクチャで位置づけを説明 | 整合 |
| §2.5 適用範囲 | 準備的・創発的課題に限定。高リスク判断は対象外 | `SECURITY.md`、`docs/system-boundary.md`、`v4/EVALUATION_PROTOCOL.md` | 評価課題を低リスクに限定 | 整合 |
| §3.1 六段階フロー | 人とAIの責任分担 | `docs/orchestration-flow.md`、`docs/core-competence.md` | READMEに要約、詳細はdocsへ | 整合 |
| §3.2 公開実装 | 固定・架空データのオフライン教材。55件のテスト | `examples/`、`tests/`、`STATUS.md`、`evidence/code-checks/` | Level 1 baselineとして固定 | 整合 |
| §3.3 実装境界 | 外部API、自由文解析、永続台帳、実務承認は未実装 | `docs/system-boundary.md`、`STATUS.md` | v4でも同じ境界を維持 | 整合 |
| §4 アクセス・ローカル導入 | 無料枠、TCO、ローカル推論のトレードオフ | `docs/roadmap.md`、`evidence/model-estimates/`、`PROJECT_FACTS.md` | 本人報告と未検証を分離 | 一部。定量評価は未実施 |
| §5 監督・ガバナンス | 事後承認だけでは実効的監督にならない | `SECURITY.md`、`LICENSING.md`、`v4/EVALUATION_PROTOCOL.md` | 停止・同意・権限を評価設計に組込む | 整合 |
| §6.1 研究方法 | 固定コミット、公開資料、選択的文献統合 | `docs/VERSION_MAP.md`、`FILES.sha256` | 版・ハッシュをv4でも追跡 | 整合 |
| §6.2 9.9倍 | 同一条件の実測ではなく、5成果物の所要期間比シナリオ | `evidence/productivity-scenario.md` | 効果主張から切り離す | 整合 |
| §6.3 評価計画 | 4条件、H1〜H4、主要・副次、棄却条件 | `PREREGISTRATION.md`、`v4/EVALUATION_PROTOCOL.md` | 運用詳細とテンプレートを追加 | 整合。未実施 |
| §6.4 指標 | 時間、品質、検証、負担、TCO、安全、失敗 | `v4/evaluation/templates/run_log.csv` | 最小列を定義 | 設計 |
| §6.5 失敗報告 | ニアミスを含む失敗を記録 | `v4/evaluation/templates/negative_case.md` | 記録テンプレートを追加 | 設計 |
| §6.6 倫理・再現性 | 事前登録、倫理審査、同意、データ保護 | `PREREGISTRATION.md`、`SECURITY.md` | 評価開始条件に明記 | 整合 |
| §7 ロードマップ | Level 1（現行）、Level 2（提案）、Level 3（将来） | `docs/roadmap.md`、`v4/RELEASE_NOTES.md` | Level 1を固定し、Level 2以降を分離 | 整合 |
| §8 考察 | 比較の質を測る。最小十分の手続き | `VISION.md`、`docs/core-competence.md` | VISIONの五つの信念へ展開 | 整合 |
| §9 結論 | 効果は未実証。独立検証が必要 | `STATUS.md`、`v4/CLAIMS_AND_EVIDENCE.md` | 現在地を明示 | 整合 |

---

## 3. 用語の対応

| 論文の用語 | repoでの表記 | 定義の要約 | 注意 |
|---|---|---|---|
| AIoS | AIオーケストレーション萃点システム | 無料・低廉なAIで編成するAI創発システム | 特定製品名ではない |
| 萃点（すいてん） | 萃点 | 差異が検証の問いへ変わる結節点 | 平均化の場所ではない |
| AINP | 一致非証明原則 | 一致は真実性を確立しない | 合意形成の否定ではない |
| 六段階フロー | 萃点フロー | 目的設定から記録までの人間主導の手順 | 公開教材は一部のみ模擬 |
| 4条件比較 | 4条件比較 | 検索のみ／単一AI／非構造化比較／構造化比較 | 未実施 |
| H1〜H4 | 検証仮説 | AI拡張、複数出力、AINP、費用・負担 | H3が主要 |
| Level 1 | 教材プロトタイプ | 固定・架空データのオフライン比較 | 現場効果なし |
| Level 2 | 半自動整理 | 公開文書・オープンデータの出典可視化 | 未実装 |
| Level 3 | 監査可能な協働基盤 | 複数AI API、永続記録、アクセス制御 | 将来構想 |
| TCO | 総保有コスト | 利用料、人件費、確認、研修、機器、電力、保守、復旧 | 無償労働を除外しない |
| 実効的監督 | ライフサイクル監督 | 事前制御から事後検証までの継続的実践 | 承認クリックだけでは不十分 |

詳細は[v4/GLOSSARY](GLOSSARY.md)を参照。

---

## 4. 主張の状態区分

論文とrepoの記述は、次の4区分で管理する。READMEやVISIONでも、この区分を混ぜない。

| 区分 | 意味 | 例 | 許される表現 |
|---|---|---|---|
| **確定** | 一次資料・公開記録で確認できる | DOI、ORCID、55件のテスト通過、ライセンス | 「確定」「記録されている」 |
| **本人報告** | 提唱者・実践者による報告。独立検証はない | 研究NPOでの活用、効率化、国産モデル利用 | 「本人が報告している」 |
| **設計提案** | 論文・repoで提案された方法・評価計画 | AINP、4条件比較、H1〜H4、Level 2〜3 | 「提案する」「設計する」 |
| **未検証** | まだ測っていない、または再現していない | 現場の時間短縮、品質、安全性、TCO、地域効果 | 「未検証」「今後の課題」 |

**禁止表現の例**： 「AIoSは生産性を9.9倍にした」「現場の負担を軽減した」「源内と連携している」「SIを実現した」。これらは、確定・本人報告・設計提案・未検証の区分を越える。

---

## 5. 既知の不一致・要照合事項

| 項目 | 現状 | v4での扱い |
|---|---|---|
| 論文の固定コミットとv4.0.0の先頭 | 論文は`27c70c2`、v4.0.0は`main`の`4826375` | 論文の分析対象は`27c70c2`のまま。v4.0.0の変更は別コミットで追跡 |
| SWHID `dd7ac8` | v3.0.0リリース時点のツリー（`74cb649`）に対応 | v3.0.0アーカイブとして明記。v4.0.0のSWHIDとは呼ばない |
| Zenodo表示のSWHID `b9fabf` | Zenodoが梱包したディレクトリ | リポジトリのルートツリーとして扱わない |
| v4.0.0 版DOI | リリース時に発行 | 取得まではConcept DOI `10.5281/zenodo.25113321` を使用 |
| 4条件比較 | 未実施 | 結果を捏造しない。テンプレートのみ提供 |
| 55件のテスト | 教材コードの挙動確認 | 現場効果・品質・安全性の証明に転用しない |
| 9.9倍 | 本人概算のシナリオ | 効果量・生産性向上率として扱わない |

---

## 6. 論文が更新されたときの手順

1. 新しい論文DOI・版・日付を[paper/README](paper/README.md)に記録する。
2. 変更された節を、この対応表の該当行に反映する。
3. 新しい主張・数値・用語を、[CLAIMS_AND_EVIDENCE](CLAIMS_AND_EVIDENCE.md)と[GLOSSARY](GLOSSARY.md)に追加する。
4. README/VISIONの該当箇所を更新し、リンク切れを検査する。
5. `PREREGISTRATION.md`の仮説・評価項目に変更がある場合は、版を上げ、変更理由を記録する。
6. `FILES.sha256`、`CITATION.cff`、`.zenodo.json`、`docs/VERSION_MAP.md`を更新する。
7. コミットメッセージに、論文DOIと変更節を記録する。

---

[README](README.md) · [用語集](GLOSSARY.md) · [主張と証拠](CLAIMS_AND_EVIDENCE.md) · [評価](EVALUATION_PROTOCOL.md) · [論文パッケージ](paper/README.md)
