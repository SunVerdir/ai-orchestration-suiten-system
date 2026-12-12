<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# AIオーケストレーション萃点システム（AIoS）v4

> **複数AIの「違い」を消さず、根拠を確かめる問いに変え、人が理由を持って決める。**
>
> v4は、構想を説明する版ではない。**比較の質を、反証できる研究の単位にする版**である。

[![Version](https://img.shields.io/badge/version-v4.0.0--draft-blue)](https://github.com/SunVerdir/ai-orchestration-suiten-system/tree/feat/v4-major-update)
[![Preprint DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25113831.svg)](https://doi.org/10.5281/zenodo.25113831)
[![Software DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25113322.svg)](https://doi.org/10.5281/zenodo.25113322)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0003--1371--5267-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0003-1371-5267)
[![Wikidata](https://img.shields.io/badge/Wikidata-Q100455577-006699)](https://www.wikidata.org/wiki/Q100455577)
[![License: MIT](https://img.shields.io/badge/code-MIT-yellow)](LICENSE)
[![Docs: CC BY 4.0](https://img.shields.io/badge/docs-CC%20BY%204.0-lightgrey)](LICENSE-DOCS)

**基準日：2026-12-12／対象ブランチ：`feat/v4-major-update`／論文版：v3.0**

---

## 1. v4の一文定義

**AIオーケストレーション萃点システム（AIoS）**とは、無料あるいは低廉なAIエージェントや生成AI無料版等で編成・構成された、業務プロセス改革や政策形成ほか日本のクリエイティビティに貢献する、**AI創発システム**のことである。

AIoSの目的は、ガバメントAI「源内」の使用が許されていない一般的な人々、あるいは資本や人手に乏しい中小企業・個人事業主等、または中小企業等のAIトランスフォーメーション（AX）で地域の再興を支援するAXエバンジェリスト等に対して、**無料または低廉な支援ツール**を担うことにある。

これは構想上の定義と目的であり、効果の実証ではない。AIoSは特定の商用サービス名でも、すべてのAIが無料であるという主張でもない。ホスト型サービスと、課題・機器が許す場合のローカル推論の双方を含み得る。目的設定、根拠確認、最終判断、説明責任は、その課題に責任を負う人が担う。

> **本リポジトリのv4は、この構想を「使えるかもしれない仕組み」から「反証できる研究プログラム」へ移すための作業台である。**

---

## 2. なぜv4なのか

v3.0は、AIoSの思想、六段階フロー、公開教材の実装境界、そして「約9.9倍は実測ではない」という留保を丁寧に記録した。その姿勢は維持する。しかしv4では、説明の巧さよりも、**どの主張を、どの条件で、どの証拠によって棄却するか**を前面に出す。

| 論点 | v3.0まで | v4 |
|---|---|---|
| 中心課題 | AI群をどう編成し、何を目指すか | 比較の質をどう測り、どこで棄却するか |
| 一致の扱い | 一致は正しさの証明ではない | **AINP**として運用要件・評価仮説へ定式化 |
| 実装の位置づけ | オフライン教材の紹介 | **Level 1 baseline**として固定し、Level 2以降と分離 |
| 評価 | 今後の比較評価計画 | **4条件比較／H1〜H4／事前登録／非採用ゲート** |
| 文書の役割 | 読み物としての説明 | 運用・検証・引継ぎのための文書体系 |
| 数値の扱い | 約9.9倍の留保 | 効果主張から切離し、シナリオ台帳へ固定 |

v4の合言葉は、**「AIを増やすな。比較の質を上げよ。」** である。モデル数、API呼出し数、回答の一致率は、それ自体では成果ではない。

---

## 3. 30秒でわかるv4

1. **人が目的と責任を持つ。** 課題、評価基準、停止条件、最終判断は人が定める。
2. **一致は証拠ではない。** AI出力間の一致は、検討順序を決める手がかりにすぎない（AINP）。
3. **差異を検証の問いに変える。** 相違・前提・欠落・出典主張を保持し、原典照合へ送る。
4. **効果はまだ証明されていない。** 公開教材は固定架空データを比較するLevel 1であり、現場効果・品質・安全性は未検証である。
5. **次の研究を先に設計する。** 検索のみ、単一AI＋根拠確認、非構造化比較、構造化比較の4条件を比較する。

> **v4の価値は「9.9倍」の再掲ではない。9.9倍を効果主張から切り離し、代わりに棄却可能な評価計画を置いたことにある。**

---

## 4. v4アーキテクチャ：6つの層

```mermaid
flowchart TB
  L0["L0 リリース同一性<br/>DOI・commit・SWHID・checksum"] --> L1["L1 人間ガバナンス<br/>目的・権限・停止・説明責任"]
  L1 --> L2["L2 ワークフロー<br/>六段階の萃点"]
  L2 --> L3["L3 証拠<br/>原典・出典・判断理由・失敗"]
  L3 --> L4["L4 評価<br/>4条件・H1〜H4・TCO・負荷"]
  L4 --> L5["L5 学習<br/>記録・再検討・次の問い"]
  L5 -.-> L1
```

| 層 | 問い | v4での担い手 | 主要な置き場 |
|---|---|---|---|
| L0 リリース同一性 | これはどの版か | タグ、DOI、commit、SHA256 | `CITATION.cff`、`.zenodo.json`、`v4/RELEASE_NOTES.md` |
| L1 人間ガバナンス | 誰が決め、誰が止めるか | 政策FDE、責任者、倫理審査 | `SECURITY.md`、`v4/EVALUATION_PROTOCOL.md` |
| L2 ワークフロー | どう比較し、どう判断するか | 人＋AIエージェント | `docs/orchestration-flow.md`、`v4/ARCHITECTURE.md` |
| L3 証拠 | 何が確認済みか | 一次資料、監査可能な記録 | `evidence/`、`v4/CLAIMS_AND_EVIDENCE.md` |
| L4 評価 | 効果をどう棄却するか | 独立評価者、事前登録 | `PREREGISTRATION.md`、`v4/EVALUATION_PROTOCOL.md` |
| L5 学習 | 次の問いは何か | 実践者、研究者、地域 | `feedback/`、`v4/WBS.md` |

この6層は、完成したソフトウェアスタックではない。**文書・コード・評価・公開を同じ研究単位として扱うための設計図**である。

---

## 5. 六段階の萃点フロー

| 段階 | 目的 | AI支援（構想） | 人間の責任（設計要件） |
|---|---|---|---|
| 1 | 目的と境界の設定 | 問いと出力形式の案を整理 | 用途、除外事項、データ許可、品質基準、停止条件を定める |
| 2 | 比較プロンプト準備 | 比較可能な候補見解を生成 | 問いと形式が課題を歪めないか確認し、入力を限定する |
| 3 | 相違の保持（萃点） | 一致、不一致、前提、欠落、出典主張を一覧化 | 一致を証明ではなく手がかりとして扱い、検証対象を選ぶ |
| 4 | 根拠と影響の確認 | 出典候補と未解決の問いを整理 | 原資料・文脈・想定影響を照合し、採用・修正・保留・棄却を決める |
| 5 | プロトタイプ作成 | 要約、チェックリスト、仕様、政策草案を作成 | 品質、適合性、許可、影響を受ける集団、リスクを確認する |
| 6 | 記録と再検討 | 変更履歴と未解決の問いの記録案を示す | 記録、共有、保持、訂正、削除が可能な情報を判断する |

公開Python教材が実際に扱うのは、**構造化された固定・架空の主張のルール比較**である。自由文の意味理解、外部AIの実行、原典の自動真偽確認、実務承認、永続監査ログは行わない。詳細は[システム境界](docs/system-boundary.md)と[STATUS](STATUS.md)を参照されたい。

---

## 6. 4条件比較とH1〜H4

v4の評価は、同じ資料パケット、同じ成果物評価基準、同じ制限時間、同じ許容品質閾値の下で、次の4条件を比較する。

| 条件 | 内容 | 主な問い |
|---|---|---|
| 条件1 | 検索のみ（生成AIなし） | 従来の調査でどこまで到達できるか |
| 条件2 | 単一AI＋根拠確認 | 単一AIは検索を上回るか |
| 条件3 | 複数AI出力の非構造化比較 | 出力を増やすだけで誤り検出は改善するか |
| 条件4 | 構造化比較（萃点／AINP） | 差異を検証の問いへ変えることに追加価値があるか |

- **H1（条件2 vs 条件1）**：単一AI＋根拠確認は、検索のみに比べ、許容品質到達時間または盲検品質を改善するか。
- **H2（条件3 vs 条件2）**：非構造化の複数出力は、誤り検出を改善するか、それとも確認負担と時間だけを増やすか。
- **H3（条件4 vs 条件3／主要仮説）**：構造化比較は、埋め込み誤り検出率と一次資料照合網羅率を高め、重大欠陥率を下げるか。
- **H4（条件4 vs 条件2・3）**：品質・安全性の変化は、全工程時間、TCO、作業負担の増加を上回るか。

主要評価項目はH3の誤り検出率と一次資料照合網羅率に限定し、H1・H2・H4は副次評価項目とする。条件4が品質・安全性で条件2・3を上回らない場合、または実質的改善なしに時間・TCO・負担が許容幅を超える場合は、その課題類型では構造化比較を**採択しない**。

> この4条件比較は**未実施**である。記載は研究計画であり、結果ではない。詳細は[評価プロトコル](v4/EVALUATION_PROTOCOL.md)と[PREREGISTRATION](PREREGISTRATION.md)を参照。

---

## 7. 現在地：何が確定し、何が未検証か

| 状態 | 内容 | 根拠 |
|---|---|---|
| **確定** | 論文DOI `10.5281/zenodo.25113831`、ソフトウェアDOI `10.5281/zenodo.25113322`、ORCID、Wikidata | Zenodo、ORCID、Wikidata |
| **確定** | v3.0 PDFは27ページ、SHA256 `f228b969...c80a98` | [VERSION_MAP](docs/VERSION_MAP.md) |
| **確定** | 固定コミット`27c70c2`で55件のテストが通過 | [STATUS](STATUS.md)、`evidence/code-checks/` |
| **確定** | 公開教材は外部AI・API・実データ・永続台帳に接続しない | `examples/`、`tests/` |
| **本人報告** | 研究NPOの政策形成・試作での活用、効率化、国産モデル利用 | [PROJECT_FACTS](PROJECT_FACTS.md)、`evidence/claims.csv` |
| **本人概算** | 約9.9倍は5成果物の所要期間比シナリオ | [生産性シナリオ](evidence/productivity-scenario.md) |
| **設計提案** | AINP、4条件比較、H1〜H4、Level 2〜3 | 論文v3.0、`PREREGISTRATION.md` |
| **未検証** | 現場の時間短縮、品質、安全性、TCO、地域効果、源内連携 | 今後の評価課題 |

**約9.9倍は、同一課題・同一品質基準で測った生産性向上率ではない。** 従来工程の日数は業界標準や公的統計ではなく、制作日数も本人の回想・概算である。この数値は、効果の証明ではなく、測定可能な問いへ移すための出発点として扱う。

---

## 8. リポジトリの歩き方

### 8.1 まず読む

| 読者 | 入口 | 得られるもの |
|---|---|---|
| 初めての人 | このREADME → [VISION](VISION.md) | AIoSの定義、目的、現在地 |
| 研究者 | [論文対応表](v4/PAPER_ALIGNMENT.md) → [評価プロトコル](v4/EVALUATION_PROTOCOL.md) | 論文の主張とrepo資産の対応、評価設計 |
| 実践者 | [六段階フロー](docs/orchestration-flow.md) → [デモ](docs/demo-walkthrough.md) | 現場での使い方と境界 |
| 批評者 | [主張と証拠](v4/CLAIMS_AND_EVIDENCE.md) → [STATUS](STATUS.md) | 何が言えて、何が言えないか |
| 開発者 | [v4アーキテクチャ](v4/ARCHITECTURE.md) → [WBS](v4/WBS.md) | 文書・コード・評価の接続 |

### 8.2 試す

Python 3.10以上、標準ライブラリのみ。APIキー、外部AI接続、ネットワークは不要である。

```bash
python3 -m unittest discover -s tests -v
python3 examples/suiten_flow_tutorial.py
python3 examples/suiten_flow_tutorial.py --interactive
python3 examples/suiten_flow_tutorial.py --decision revise --reason '根拠を確かめて文案を修正する'
python3 examples/suiten_flow_tutorial.py --json
python3 tools/check_repository.py
```

これは、架空のチェックリスト検討を通じて、構造化された架空の視点を比較する教材である。意味理解による自由文比較、原典の自動真偽確認、外部AIの実行、実務承認、食堂運営、給付判定、食品安全判断、個人データ処理は行わない。

### 8.3 評価する

評価を始める前に、[PREREGISTRATION](PREREGISTRATION.md)のH1〜H4、主要・副次評価項目、棄却・非採用ゲートを確認する。研究デザイン、サンプル数、統計手法は、予備調査と主要評価項目に基づいて事前に固定する。便宜的な固定人数や、尺度確定前の特定検定を慣例で選ばない。

```text
PREREGISTRATION.md
  → v4/EVALUATION_PROTOCOL.md
  → v4/evaluation/templates/run_log.csv
  → v4/evaluation/templates/decision_record.md
  → v4/evaluation/templates/negative_case.md
```

---

## 9. リポジトリ構成

| パス | 役割 | v4での位置づけ |
|---|---|---|
| `README.md` | 全体入口 | v4で全面刷新 |
| `VISION.md` | 長期ビジョンと検証倫理 | v4で全面刷新 |
| `v4/` | v4の設計・論文対応・評価・WBS | **新規**。v4の運用ハブ |
| `docs/` | v3.0の知識ベース | 保持。歴史的経緯と詳細説明 |
| `examples/` | オフライン教材 | Level 1 baseline |
| `tests/` | 55件のテスト | 教材コードの挙動確認 |
| `evidence/` | 主張・証拠索引 | v4の主張台帳と接続 |
| `PREREGISTRATION.md` | 評価の事前登録テンプレート | v4評価の基準文書 |
| `STATUS.md` | 実装・実証の現在地 | 更新対象。v4でも参照 |
| `PROJECT_FACTS.md` | 主体・体制・確定情報 | 更新対象。v4でも参照 |
| `CITATION.cff` / `.zenodo.json` | ソフトウェアv3.0.0のメタデータ | 保持。v4リリース時に更新 |
| `assets/` / `demo/` | 図版・動画・デモ素材 | コミュニケーション用。効果の証拠ではない |
| `feedback/` / `resources/` | 意見・公開資源 | 地域・研究者との接続 |

新規フォルダの設計、配置ルール、既存資産の移行方針は[フォルダ設計](v4/FOLDER_DESIGN.md)と[アーキテクチャ対応表](v4/ARCHITECTURE.md)に記す。

---

## 10. 論文との関係

本リポジトリのv4は、査読前ワーキングペーパー **「AIオーケストレーション萃点システム（AIoS）の設計と実装境界」v3.0**（DOI: [10.5281/zenodo.25113831](https://doi.org/10.5281/zenodo.25113831)）に準拠する。

- 論文は、AIoSの定義、AINP、六段階フロー、4条件比較、H1〜H4、Level 1〜3、限界を提示する。
- 本リポジトリは、その設計をコード・文書・評価テンプレート・リリース管理へ落とす。
- 論文自体もAIoSプロジェクトの成果物である。ただし、公開教材が論文を自動生成したわけではなく、論文の作成過程は教材の性能評価ではない。
- 論文の主張とrepo資産の対応は[論文対応表](v4/PAPER_ALIGNMENT.md)、用語は[用語集](v4/GLOSSARY.md)、論文メタデータは[論文パッケージ](v4/paper/README.md)を参照。

---

## 11. 引用とライセンス

**論文**

> 菅野敦也（2026）「AIオーケストレーション萃点システム（AIoS）の設計と実装境界：資源制約下の業務・政策形成と日本のクリエイティビティへの貢献を目指す人間主導の低廉なAI活用構想」v3.0、Zenodo。https://doi.org/10.5281/zenodo.25113831

**ソフトウェア**

> Sugano, Atsunari (2026). AI Orchestration Suiten System (AIoS): Offline Teaching Prototype and Evaluation Protocol (v3.0.0). Zenodo. https://doi.org/10.5281/zenodo.25113322

自作コードは[MIT](LICENSE)、自作文書は[CC BY 4.0](LICENSE-DOCS)である。画像、動画、AIサービス画面、モデル出力などは各出典・権利条件に従い、これらのライセンスを一括適用しない。詳細は[LICENSING](LICENSING.md)と[THIRD_PARTY_NOTICES](THIRD_PARTY_NOTICES.md)を参照。

---

## 12. リリース同一性とSWHIDの注記

v3.0.0のSoftware Heritageディレクトリは `swh:1:dir:dd7ac8af00e2c95e33c8aacbab39c77074b4a8fb` である。これはv3.0.0リリース時点のツリー（コミット`74cb649`）に対応し、v4ブランチの先頭を指すものではない。Zenodoソフトウェアレコードに表示される `swh:1:dir:b9fabfdd7fab03d800b4841dac5a03847397b813` は、Zenodoが梱包したディレクトリであり、リポジトリのルートツリーではない。

v4のSWHIDは、v4公開後にSoftware Heritageへ保存要求を行い、確定した時点で[リリースノート](v4/RELEASE_NOTES.md)に追記する。**現時点で、v4がSWHにアーカイブ済みであるとは主張しない。**

[![v3.0.0 archived](https://img.shields.io/badge/v3.0.0%20archived-swh%3A1%3Adir%3Add7ac8af00e2c95e33c8aacbab39c77074b4a8fb-0077b6)](https://archive.softwareheritage.org/swh:1:dir:dd7ac8af00e2c95e33c8aacbab39c77074b4a8fb)

---

## 13. v4が主張しないこと

- 公開教材が、実運用のオーケストレーションランタイムであること。
- 複数AIの一致が、真実性・品質・安全性を保証すること。
- 約9.9倍が、同一条件で測定された生産性向上率であること。
- 子ども食堂、自治体、地域企業の現場で導入済みであること。
- 給付、資格、食品安全、医療、法務、予算配分を自動判断できること。
- ガバメントAI「源内」、フィジカルAI、SI（超知能）と接続済みであること。
- v4がSWHにアーカイブ済み、またはv4 DOIが発行済みであること。

これらは「できていない」ことを恥じるリストではない。**研究の現在地を正確に示すための境界線**である。

---

## 14. 次の一歩

1. **読む**：[VISION](VISION.md)で思想と検証倫理を確認する。
2. **対応を見る**：[論文対応表](v4/PAPER_ALIGNMENT.md)で、論文の主張がrepoのどこに接続するか確認する。
3. **評価を設計する**：[評価プロトコル](v4/EVALUATION_PROTOCOL.md)で、4条件比較の運用詳細を確認する。
4. **ローカルに置く**：[ローカル設置手順](v4/LOCAL_SETUP_JA.md)で、`C:\dev\ai-orchestration-suiten-system-v4` に新しい作業コピーを作る。
5. **批判を返す**：[feedback](feedback/README.md)またはIssueで、AINP、H1〜H4、9.9倍シナリオ、実効的監督指標への反論を寄せる。

---

**違いを問いに、根拠を判断に、判断を社会の試作へ。**

菅野 敦也｜NPO法人 超教育ラボラトリー Inc.｜Society5.0事業部 AI駆動開発チーム
