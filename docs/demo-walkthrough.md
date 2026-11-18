# 3分で試す｜違いから、人の最終判断へ

> 複数AIの「違い」を消さず、根拠を確かめる問いに変え、人が理由を持って決める。

Python 3.10以上、追加ライブラリ・アカウント・APIキー不要です。ZIPを展開した `ai-orchestration-suiten-system` フォルダで実行します。Windowsでは `python` または `py -3`、Linux/macOSでは必要に応じて `python3` を使ってください。

## 1. 比較を読む

```bash
python examples/suiten_flow_tutorial.py
```

固定の架空四視点から、論点別の比較が計算されます。自由文の意味解析ではなく、教材作者が明示した論点・値・前提のルール比較です。

| 論点 | 表示される違い | 人へ返す問い |
|---|---|---|
| チェック欄の数 | 3と8という相違 | 見落としと記録負担をどの基準で比べるか |
| 担当確認 | 記載した2視点は一致、他2視点は未記載、出典なし | 一致だけで採用してよいか |
| 未確認欄 | 単独提案、架空教材メモあり | 他の視点と現場条件に照らしてどう確かめるか |
| アレルギー確認 | 人の判断をAIへ委任する禁止提案あり | 自動化案を除外し、人の責任をどう保つか |

禁止例は安全手順の指導ではなく、AIへの自動委任を拒む境界の表示です。「単独提案」は誤りや統計的外れ値と同義ではありません。

[実行して生成した全文](../examples/sample_output.txt)と[JSON例](../examples/sample_result.json)も参照できます。

## 2. 理由を伴う判断を試す

```bash
python examples/suiten_flow_tutorial.py --decision revise --reason "根拠を確かめて文案を修正する"
python examples/suiten_flow_tutorial.py --interactive
```

修正・保留・棄却で次の問いが変わります。対話時の理由は必須です。既定の保留にはプログラムが固定の理由を付けます。それ以外の明示的な判断で `--reason` を省くと停止します。理由は200文字以内とし、個人情報・機密情報は入れないでください。

```bash
python examples/suiten_flow_tutorial.py --decision adopt --reason "2視点が一致しているから"
```

この例は**エラー終了します**。多数決・一致だけで採用は通りません。採用するには対象の論点・候補・教材資料への紐付けと、人による照合申告が必要です。

## 3. 架空資料の照合申告を試す

```bash
python examples/suiten_flow_tutorial.py --show-sources
python examples/suiten_flow_tutorial.py --decision adopt --topic "未確認欄" --value "残す" --reason "教材上で未確認欄の案を選ぶ" --source fixture-note-01 --source-note "架空教材メモに当該案があることを読んだ"
```

この場合の採用は**教材内の選択だけ**です。資料は実在原典ではなく、プログラムは照合内容・人物の本人性・原典の真正性を保証しません。`operational_approval` は常に `false`。別の論点の資料、空の照合理由、安全判断の自動委任案では通りません。

## 4. 記録と次の問いを見る

```bash
python examples/suiten_flow_tutorial.py --json
python -m unittest discover -s tests -v
python tools/check_repository.py
```

JSONは比較結果、対象論点、判断理由、照合申告、次の問いを結んだ1件のメモリ内レコードを含みます。固定の教材IDであり、本番の監査台帳ではありません。教材自身はファイルに保存せず、外部対話を自動収集せず、AIモデルを学習・更新しません。シェルのリダイレクトでJSONを保存する場合は、利用者自身のファイル操作です。GitHubへ実行メモを公開する前に内容を点検してください。

## コードの読む順

| 六段階 | 対応する関数 | 範囲 |
|---|---|---|
| 1 課題設定 | `sample_policy_prompt` | 固定の架空課題 |
| 2 比較の問い | `build_suiten_prompt` | 固定テンプレート |
| 3 構造化 | `fixture_perspectives` → `compare_claims` | 明示キー・値・前提・欠落の比較 |
| 4 人の判断 | `review_candidate` | 理由・候補別照合申告の教材ゲート |
| 5 反復 | `next_question_for` | 判断ごとの次の問い |
| 6 記録 | `memory_record` | 非保存のレコード1件 |

入口は[チュートリアル](../examples/suiten_flow_tutorial.py)、比較と判断ゲートは[コア](../examples/suiten_core.py)に分けています。ファイルの行番号に依存しない案内です。

[README](../README.md) · [コアコンピタンス](core-competence.md) · [評価プロトコル案](evaluation-protocol.md)
