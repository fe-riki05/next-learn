# プリセット47：手書きノート×ジャーナル

方眼紙にマスキングテープ・付箋・マーカー線を重ねた、文房具とノート紙面のリアルな再現デザイン。勉強系・手帳術・まとめノート風のコンテンツに最適（24番ナイーブアートとは別物）。

## キャラクター
- 雰囲気：手書き感、勉強、丁寧、親しみ、文房具、まとめノート
- 強度：subtle
- ターゲット：勉強・自己管理好きな層、手帳ユーザー、学び直し社会人、学生
- 用途：勉強系コンテンツ、手帳術・ノート術解説、まとめスライド、習慣記録、知識整理系

## カラーパレット（必須HEX指定）

| 役割 | HEXコード | 色名 |
|---|---|---|
| 背景メイン | `#FBF8F1` | ノートペーパー |
| 背景アクセント | `#EDF2F5` | 方眼ブルーグレー |
| メインカラー | `#3F6FA8` | インクブルー |
| サブカラー1 | `#E9A5B8` | マステピンク |
| サブカラー2 | `#A8C6A0` | マステグリーン |
| 強調色 | `#F5A623` | マーカーオレンジ |
| カード背景 | `#FFF6C9` | 付箋イエロー |
| カード枠線 | `#E3DCCB` | ペーパーベージュ |
| メイン文字 | `#33475B` | 万年筆ネイビー |
| 補助文字 | `#8C97A3` | 鉛筆グレー |

## 装飾要素（必須）

- **方眼紙背景**：薄いブルーグレーの方眼グリッドをノート紙面全体に敷く
- **マスキングテープ**：ピンク・グリーンの半透明マステで見出しや画像の角を留める
- **付箋**：黄色・ピンクの正方形付箋にポイントを書き、少し傾けて貼る
- **蛍光マーカー線**：重要語にオレンジやイエローの半透明マーカーをザッと引く
- **手書き風矢印・囲み**：ペン書き風のゆるい矢印、丸囲み、下線
- **ノートの綴じ穴・リング**：左端にルーズリーフ穴やリングノートの綴じ表現
- **文房具小物**：鉛筆・クリップ・消しゴム・定規を隅に小さく配置

## フォント指定

- **見出し**：手書き風の太めペン文字（クレー / 手書きゴシック風）、万年筆ネイビー
- **本文**：読みやすい手書き風または細めゴシック、万年筆ネイビー
- **アクセント**：インクブルー太字＋マーカーオレンジの蛍光線

## 雰囲気キーワード（ChatGPTプロンプト用・英語）

```
"handwritten study notebook slide, graph paper grid background,
washi masking tape in pink and green, yellow sticky notes slightly tilted,
highlighter marker strokes in orange and yellow, fountain pen navy ink,
hand-drawn arrows circles and underlines, loose-leaf binder holes on left edge,
pencil clip and eraser props, cozy Japanese study journal aesthetic,
neat organized note-taking layout, warm paper texture, clean and readable"
```

## 各パターンへの適用ルール

| パターン | このテーマでの装飾 |
|---|---|
| ⑰ タイトル | タイトルをマステで留めた白カードに手書き風文字、方眼背景＋左端に綴じ穴 |
| ⑲ AGENDA | 各項目を付箋風カードで縦に並べ、番号は手書き丸数字、マーカー線を添える |
| ⑳ SECTION扉 | セクション番号を大きなインクブルー手書き文字、下にマーカーの太線 |
| ⑤ 2カラム対比 | 左右を色違いの付箋（イエローvsピンク）で対比、VSは手書き風の吹き出し |
| ⑦ プロセスフロー | 手書き風矢印でつなぎ、各ステップは方眼上の白カード＋マステ留め |
| ⑮ 1点強調 | 中央メッセージをペン書き二重丸囲み＋マーカー線で強調、周囲に文房具小物 |

## 完全再現プロンプト例（覚えるより仕組み化）

```
横長16:9のスライドを1枚作成してください。

【レイアウト】
- パターン⑮ 1点強調型
- 上部にタイトル
- 中央に大きなメッセージを手書き囲みで強調
- 下部に付箋で補足ポイント2つ

【デザイン：手書きノート×ジャーナル】
- 背景: #FBF8F1 warm note paper with light #EDF2F5 graph grid lines all over
- 背景装飾:
  - Loose-leaf binder holes along the left edge
  - Semi-transparent washi tape pieces: pink #E9A5B8 top-left, green #A8C6A0 bottom-right
  - Small pencil and paper clip illustrations in corners
- タイトル「お金の勉強ノート」: handwritten style navy ink #33475B on a white card fixed with washi tape
- 中央メッセージ:
  - Large handwritten style text in ink blue #3F6FA8
  - Rough hand-drawn double circle around it in navy #33475B
  - Orange #F5A623 highlighter stroke under the key word
- 付箋×2（下部）:
  - Yellow sticky notes #FFF6C9, slightly tilted, with short navy text
  - Small hand-drawn arrows pointing to them

【テキスト内容】※必ず日本語で表示
- タイトル: 「お金の勉強ノート」
- 中央メッセージ: 「覚えるより、仕組み化する」
- 付箋1: 「先取り貯金は自動振込に」
- 付箋2: 「固定費は年1回だけ見直す」

【厳守事項】
- 日本語表示厳守
- 16:9比率
- 文字は読みやすく、手書き風でも崩しすぎない
- 方眼線は薄く、文字の邪魔をしない
- 文房具の再現がテーマ。イラスト過多にせずノート紙面らしく
```

## 派生バリエーション提案

- **モノクロ勉強ノート**：色数を絞り鉛筆＋赤ペンのみの受験ノート風
- **ジャーナル×コラージュ**：切り抜き写真とスタンプを足して日記・手帳デコ風
- **ホワイトボード風**：方眼紙をホワイトボードに変え、マグネットと黒ペンで講義風
- **クラフト紙ノート**：背景をクラフト紙に変えてナチュラル・カフェ勉強風
