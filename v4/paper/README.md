<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Paper Package｜論文v3.0のメタデータ

**このフォルダは、論文のメタデータと参照先を記録する。論文PDFの正本はZenodoであり、リポジトリには重複同梱しない。**

---

## 1. 書誌情報

| 項目 | 値 |
|---|---|
| タイトル | AIオーケストレーション萃点システム（AIoS）の設計と実装境界：資源制約下の業務・政策形成と日本のクリエイティビティへの貢献を目指す人間主導の低廉なAI活用構想 |
| 英語タイトル | Design Rationale, Implementation Boundary, and Evaluation Protocol for the AI Orchestration Suiten System (AIoS): Human-Guided Low-Cost AI Workflows under Resource Constraints in Japan |
| 著者 | 菅野 敦也（Atsunari Sugano） |
| 所属 | NPO法人 超教育ラボラトリー／経営DXラボ |
| ORCID | [0009-0003-1371-5267](https://orcid.org/0009-0003-1371-5267) |
| Wikidata | [Q100455577](https://www.wikidata.org/wiki/Q100455577) |
| 版 | v3.0（SOTA改訂版） |
| 日付 | 2026-12-12 |
| ページ数 | 27ページ（A4） |
| 言語 | 日本語主版、英語要旨併記（`ja-JP`） |
| 文書種別 | 査読前ワーキングペーパー |
| ライセンス | CC BY 4.0（本文） |
| 論文DOI | [10.5281/zenodo.25113831](https://doi.org/10.5281/zenodo.25113831) |
| ソフトウェアv3.0.0版DOI | [10.5281/zenodo.25113322](https://doi.org/10.5281/zenodo.25113322) |
| ソフトウェアv4.0.0版DOI | [10.5281/zenodo.25122316](https://doi.org/10.5281/zenodo.25122316) |
| ソフトウェアConcept DOI | [10.5281/zenodo.25113321](https://doi.org/10.5281/zenodo.25113321) |

---

## 2. 成果物ハッシュ

| 成果物 | SHA256 | 備考 |
|---|---|---|
| 論文PDF `AIoS_Preprint_2026-12-12_JA_SOTA.pdf` | `f228b96927d4c3d1eeb46f43c31c9b25d7f940e55541e261bf507d0d82c80a98` | 27ページ、DOI挿入済み |
| 論文ZIP | `852bc32f67aafec20d9a91013366c74eeb25bfd460337d81d0cddb9f4abbe2ce` | v3.0ソース一式 |

ハッシュは、再ビルド時に更新する。`docs/VERSION_MAP.md`の記録と照合する。

---

## 3. 論文の構成

| 節 | 内容 |
|---|---|
| 表紙・メタデータ | タイトル、著者、DOI、ライセンス、版 |
| 日本語要旨 | 定義、AINP、実装境界、4条件評価、限界 |
| English Abstract | 英語要旨 |
| §1 研究課題 | 日本の資源制約、AIアクセス、実践的監督 |
| §2 AIoSの設計構想 | 定義、萃点、AINP、関連研究、位置づけ、適用範囲 |
| §3 ワークフローと実装境界 | 六段階、公開教材、実装境界、再現性 |
| §4 アクセス・負担可能性・ローカル導入 | TCO、ローカル推論、低リスク試行 |
| §5 監督・ガバナンス | 実効的監督、ガバナンス資料、責任 |
| §6 研究方法と限界 | 固定コミット、9.9倍、4条件評価、指標、失敗、倫理 |
| §7 ロードマップ | Level 1〜3 |
| §8 考察 | 比較の質、最小十分の手続き、公平性 |
| §9 結論 | 効果は未実証、独立検証の必要性 |
| 著者声明 | 利益相反、AI利用、研究倫理 |
| 参考文献・用語集・補足注 | 引用、用語、解釈 |

---

## 4. 引用

**日本語**

> 菅野敦也（2026）「AIオーケストレーション萃点システム（AIoS）の設計と実装境界：資源制約下の業務・政策形成と日本のクリエイティビティへの貢献を目指す人間主導の低廉なAI活用構想」v3.0、Zenodo。https://doi.org/10.5281/zenodo.25113831

**BibTeX（例）**

```bibtex
@misc{sugano2026aios,
  author       = {Sugano, Atsunari},
  title        = {AIオーケストレーション萃点システム（AIoS）の設計と実装境界},
  year         = {2026},
  version      = {3.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25113831},
  url          = {https://doi.org/10.5281/zenodo.25113831},
  note         = {査読前ワーキングペーパー。日本語主版、英語要旨併記。}
}
```

**ソフトウェア**

> Sugano, Atsunari (2026). AI Orchestration Suiten System (AIoS): Offline Teaching Prototype and Evaluation Protocol (v3.0.0). Zenodo. https://doi.org/10.5281/zenodo.25113322

> Sugano, Atsunari (2026). AI Orchestration Suiten System (AIoS) (v4.0.0). Zenodo. https://doi.org/10.5281/zenodo.25122316

---

## 5. 論文とリポジトリの関係

- 論文は、AIoSの設計思想、AINP、六段階フロー、4条件評価、H1〜H4、Level 1〜3、限界を提示する。
- リポジトリv4は、論文の設計をコード・文書・評価テンプレート・リリース管理へ落とす。
- 論文自体もAIoSプロジェクトの成果物である。ただし、公開教材が論文を自動生成したわけではなく、論文の作成過程は教材の性能評価ではない。
- 論文の分析対象は、固定コミット`27c70c2ca1773c226e69ce4ba4e9fce6a6a2ef19`である。v4.0.0の変更は、別コミットで追跡する。
- 論文の主張とrepo資産の対応は、[PAPER_ALIGNMENT](../PAPER_ALIGNMENT.md)を参照する。

---

## 6. 注意

- 本論文は査読前であり、独立した査読・追試を経ていない。
- 約9.9倍は、同一条件の実測ではなく、本人概算の所要期間比シナリオである。
- 55件のテストは、教材コードの選択された挙動の確認であり、現場効果・品質・安全性の証明ではない。
- 4条件比較は未実施である。
- 子ども食堂、自治体、地域企業の現場導入、源内連携、SIの実現を主張しない。

---

[論文DOI](https://doi.org/10.5281/zenodo.25113831) · [v4 README](../README.md) · [論文対応](../PAPER_ALIGNMENT.md) · [VERSION_MAP](../../docs/VERSION_MAP.md)
