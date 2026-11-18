# デモ・動画資料

本リポジトリからは、[60秒実証コンセプト動画](https://www.youtube.com/watch?v=9FexVEs6zT0)をYouTubeで視聴できます。READMEではサムネイル画像を動画リンクとして表示します。動画ファイル自体はリポジトリに複製していません。

ここに置く `scenario_v3.md`、`scene_index.csv`、`scene_manifest_v3.json`、`narration_v3.txt` は、別のGENIAC-PRIZE向け9場面・170秒の編集シナリオに関する資料です。60秒動画の台本や実演記録と同一ではなく、シナリオに記載した実証・実演・将来計画の状態は、個別に確認してください。

| ファイル | 内容 |
|---|---|
| [scenario_v3.md](scenario_v3.md) | 9場面のナレーションと編集メモ |
| [scene_index.csv](scene_index.csv) | 9場面の時刻・役割・主張ID |
| [scene_manifest_v3.json](scene_manifest_v3.json) | 編集用JSON。特定ベンダーのAPI入力ではありません |
| [narration_v3.txt](narration_v3.txt) | ナレーション部分の抽出テキスト。合成音声ではありません |

9場面の総尺170秒は編集上の目標で、実際の動画尺の測定値ではありません。このフォルダの資料は、動画が既に完成した証拠や現場実証の証拠ではありません。

## 六段階フローを体験する

動画視聴に加え、リポジトリルートで次の教材を実行できます。

```bash
python3 examples/suiten_flow_tutorial.py
python3 examples/suiten_flow_tutorial.py --interactive
python3 -m unittest discover -s tests -v
```

チュートリアルは標準ライブラリだけで動き、外部AI・ネットワーク・実データに接続しません。表示される複数視点は架空データです。
