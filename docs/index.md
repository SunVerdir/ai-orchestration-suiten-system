# 全資料の入口

> **v4の最新入口：** ルート[README](../README.md)と[VISION](../VISION.md)を刷新し、論文対応・評価・WBSは[v4/README.md](../v4/README.md)に集約しました。以下のv3.0文書は、詳細な知識ベースとして保持しています。

初めての方は、**コア → 教材 → 現在地 → VISION**の順でどうぞ。本人報告、教材の動作、未検証事項、未来構想はそれぞれ別の情報です。

## まず読む

| 資料 | 読めること |
|---|---|
| [README](../README.md) | 方法論の入口、図・動画、Quick Start |
| [コアコンピタンス](core-competence.md) | 五つの能力と人の理由ゲート |
| [デモの歩き方](demo-walkthrough.md) | 架空教材の操作と出力の読み方 |
| [STATUS](../STATUS.md)／[証拠索引](../evidence/README.md) | 本人報告・確認状態・実装と限界 |
| [生産性シナリオ](../evidence/productivity-scenario.md) | 約9.9倍の本人概算・仮置き前提・計算と限界 |
| [VISION](../VISION.md) | 本人提供の開発背景と地域への志 |
| [用語集](glossary.md) | 政策FDE、AEW、HITL、SIなどの意味と境界 |
| [PROJECT_FACTS](../PROJECT_FACTS.md) | 応募主体、体制、確定した前提 |

## 方法・構成・評価

| 資料 | 読めること |
|---|---|
| [全体概要](overview.md) | 政策形成から現場を支える課題設定 |
| [萃点フロー](orchestration-flow.md) | 六段階の手順と役割 |
| [システム構成](architecture.md) | 人側・AI側の役割と記録の設計 |
| [現在のシステム境界](system-boundary.md) | 現行機能と未実装機能の区別 |
| [業務プロセス改革](process-reform.md) | 政策形成の仕事を組み替える設計 |
| [評価手順](evaluation-protocol.md) | 未実施の同条件評価案。教材の動作確認・本人報告との区別 |
| [検証ロードマップ](roadmap.md) | 再現性、当事者との設計、模擬評価、限定試行の条件 |
| [参照資料](references.md) | 構想背景・公開表示の参照先 |

GENIAC-PRIZEテーマ1との関連は、[全体概要](overview.md)・[README](../README.md)へ。業務プロセス改革・評価手順は、本プロジェクトによる**非公式な審査論点への導線**であり、公式の評価・認定ではありません。

## 政策構想・社会への接続

| 資料 | 読めること |
|---|---|
| [政策プロトタイプ群](policy-prototype-portfolio.md) | 子ども食堂DAO、Metaマルシェ、大人食堂構想 |
| [萃点と政策スタブの統合](suiten-policy-stub-synthesis.md) | 方法論と政策試作の接続 |
| [社会実装戦略](social-implementation-strategy.md) | 現場へ届けるための検討 |
| [将来の応用仮説](future-applications.md) | 未実装・未実証の応用候補と安全条件 |
| [改善の萃点](improvement-decisions.md) | 今回の5案・本文助言を選別した理由 |

## 教材・デモ制作

| 資料 | 内容 |
|---|---|
| [Pythonチュートリアル](../examples/suiten_flow_tutorial.py) | 固定・架空例によるローカル教材の実行入口 |
| [比較コア](../examples/suiten_core.py) | 構造化主張のルール比較と理由ゲート |
| [サンプル出力](../examples/sample_output.txt) | 生成した架空出力。実在の業務記録ではない |
| [JSON例](../examples/sample_result.json) | 実行して生成した非保存教材レコードの例 |
| [教材テスト](../tests/) | 教材の指定ルールを点検するコード |
| [実行済みテスト記録](../evidence/code-checks/test_results.txt) | 2026-12-02に制作環境で55件通過。現場効果の証明ではない |
| [デモ制作案内](../demo/README.md) | 公開デモ用の制作素材と扱い方 |
| [シナリオ](../demo/scenario_v3.md)／[ナレーション](../demo/narration_v3.txt) | デモの構成と台詞 |
| [場面索引](../demo/scene_index.csv)／[場面マニフェスト](../demo/scene_manifest_v3.json) | 場面ごとの制作情報 |
| [マニフェスト整備ツール](../tools/prepare_scene_manifest.py) | 場面情報を整える補助コード |
| [マニフェストのテスト](../tests/test_prepare_scene_manifest.py) | 補助ツールの点検 |
| [README用編成・構成図](../assets/ai-orchestration-suiten-configuration-1.webp)／[VISION用萃点循環図](../assets/ai-orchestration-suiten-configuration-2.webp) | 人側の総監督、AI構成例、萃点と次の問いの概念図 |
| [政策構想図1](../assets/ai-orchestration-suiten-diagram-1.png)／[政策構想図2](../assets/ai-orchestration-suiten-diagram-2.png) | 地域構想図。実在施設・稼働中の制度を示さない |
| [YouTube動画](https://www.youtube.com/watch?v=9FexVEs6zT0) | 既存の実証コンセプト動画 |

## 証拠・参照・フィードバック

| 資料 | 内容 |
|---|---|
| [証拠索引](../evidence/README.md)／[主張一覧](../evidence/claims.csv) | 主張と確認状態・参照先 |
| [AI推定の説明](../evidence/model-estimates/README.md)／[回答索引](../evidence/model-estimates/responses.csv) | AIの推定回答。実測・真偽証明と区別 |
| [ローカルモデル評価メモ](../evidence/model-estimates/local-model-review.md)／[回答](../evidence/model-estimates/local_model_response.csv) | 国産軽量モデルに関する整理 |
| [制作記録の説明](../evidence/production/README.md)／[判断索引](../evidence/production/decisions.csv) | 制作来歴に関する索引と境界 |
| [公開参照先の説明](../resources/README.md)／[一覧](../resources/public_resources.csv) | 外部の公開資源への入口 |
| [フィードバック](../feedback/README.md) | 意見・現場の声を受け取るための案内 |

## 公開・再利用

| 資料 | 内容 |
|---|---|
| [参加・提案方法](../CONTRIBUTING.md) | 変更・意見を寄せるときの案内 |
| [公開手順](../PUBLISH.md) | GitHub公開前の確認と操作 |
| [ローカルPCから既存リポジトリへ反映](../LOCAL-GITHUB-PUBLISH-JA.md) | バックアップ、上書き、テスト、差分確認、本人によるPush |
| [公開補助スクリプト](../scripts/) | シェル・PowerShell向けの補助 |
| [ローカル検査](../tools/check_repository.py)／[GitHub Actions設定](../.github/workflows/check.yml) | 相対リンク・CSV/JSON・教材の検査。GitHub上の実行は未実施 |
| [安全と情報管理](../SECURITY.md) | 外部AI出力・判断・入力・公開の境界 |
| [ライセンス区分](../LICENSING.md) | 自作コード・自作文書・素材の境界 |
| [MIT](../LICENSE)／[CC BY 4.0](../LICENSE-DOCS) | 自作コード／自作文書の許諾文 |
| [第三者素材一覧](../THIRD_PARTY_NOTICES.md) | 提供画像・動画等の別区分と確認事項 |

リンク先の存在だけで、主張の正しさ、公開権限、導入効果を認定しません。再利用時は資料ごとの状態・出典・権利区分を確認してください。
