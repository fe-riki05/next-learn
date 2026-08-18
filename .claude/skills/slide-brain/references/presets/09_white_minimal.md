# プリセット09：白×ミニマル（クリーン・洗練）

スイス・デザインや北欧モダンの影響を受けた、究極にシンプルで読みやすいスライド。情報を主役にする。

## キャラクター
- 雰囲気：洗練、ミニマル、クリーン、知的、上品
- 強度：subtle〜moderate
- ターゲット：ビジネス層、知的層、女性層、上級者
- 用途：コンサル提案、お金系教育（信頼重視）、講座、上品なLP

## カラーパレット（必須HEX指定）

| 役割 | HEXコード | 色名 |
|---|---|---|
| 背景メイン | `#FFFFFF` | ピュアホワイト |
| 背景アクセント | `#F8F9FA` | オフホワイト |
| メインカラー | `#212529` | ニアブラック |
| サブカラー1 | `#6C757D` | グレー |
| サブカラー2 | `#DEE2E6` | 薄グレー |
| 強調色 | `#0066FF` | アクセントブルー（差し色1色のみ） |
| 注意色 | `#DC3545` | 赤（最小限の使用） |
| メイン文字 | `#212529` | ほぼ黒 |
| 補助文字 | `#6C757D` | グレー |
| 罫線 | `#E9ECEF` | 極薄グレー |

## 装飾要素（最小限）

- **余白**：余白こそが装飾。スライドの30-40%は何もない空間に
- **細い罫線**：1pxの薄グレー線で要素を区切る
- **アクセントカラー1色**：青を強調用に1スライド1〜2箇所のみ
- **シンプルアイコン**：線アイコン（line icon）のみ、塗りつぶしなし
- **タイポ重視**：装飾の代わりにフォント階層で見せる

## フォント指定

- **見出し**：細字〜中太字サンセリフ（Inter / Helvetica Neue / Noto Sans JP Light）
- **本文**：レギュラーサンセリフ
- **数字**：大型細字（Display Font推奨）
- **アクセント**：太字、ブルー

## 雰囲気キーワード（ChatGPTプロンプト用・英語）

```
"minimal modern design, swiss design influence, white background,
extreme whitespace, clean typography hierarchy, single accent blue,
thin grey rule lines, line icons only no fills, sophisticated minimalism,
apple keynote aesthetic, refined and understated, intelligent presentation,
no decoration except essential, premium minimal, content-first design"
```

## 各パターンへの適用ルール

| パターン | このテーマでの装飾 |
|---|---|
| ⑰ タイトル | タイトル中央配置、細い罫線で下を区切るのみ |
| ⑲ AGENDA | 番号は薄グレー、項目名のみ、最小限の罫線 |
| ⑳ SECTION扉 | 「01」を超大型薄グレー、メインを黒太字 |
| ⑤ 2カラム対比 | カードなし、罫線で区切るだけ、VSは細字 |
| ⑫ 警告リスト | ⚠を赤で1個のみ、項目は黒文字、装飾無し |
| ⑥ 数字インパクト | 数字を超巨大細字、青で強調 |

## 完全再現プロンプト例（数字インパクト）

```
横長16:9のスライドを1枚作成してください。

【レイアウト】
- パターン⑥ 数字インパクト3並列型
- 上部に小さな見出し
- 中央に大きな数字3つ＋短い説明
- 下部に細い罫線のみ

【デザイン：白×ミニマル】
- 背景: #FFFFFF pure white, no gradient
- 上部見出し: #6C757D grey, small uppercase letter-spaced text
- 3つの大型数字:
  - Font size very large (40-50% of slide height)
  - Display font, light weight
  - Color: black #212529 with the most important one in #0066FF blue
  - Plenty of whitespace between numbers
- 説明テキスト: #6C757D grey, regular weight, below each number
- 区切り: thin 1px #E9ECEF line between numbers
- 下部: thin horizontal rule #E9ECEF
- 全体: extreme whitespace, breathe room, gallery-quality

【テキスト内容】※必ず日本語で表示
- 上部見出し: 「ショート動画の現実」
- 数字1: 「60〜70%」「冒頭2秒で離脱」
- 数字2: 「約10%」「最後まで見る人」
- 数字3: 「重要」「中身より入口」（テキスト型）

【厳守事項】
- 日本語表示厳守
- 16:9比率
- 装飾は最小限（罫線のみ）
- 余白を活かして洗練された印象
- 文字は読みやすさ最優先
- 「シンプルに」を超えて「ミニマル」レベルに
```

## 派生バリエーション提案

- **白×ガラス**：グラスモーフィズム要素を追加
- **白×和風**：墨絵要素を加えてジャパニーズミニマル
- **白×水彩**：パステル水彩アクセント追加で柔らかく
- **白×子ども向け**：パステル＋丸み追加で優しい教育感
