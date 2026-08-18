# プリセット03：ブルー×コミック（青空・雷・吹き出し）

参考実例：30枚スライドのブルー版。青空＋雲＋雷マーク＋アメコミ吹き出しのポップ感。

## キャラクター
- 雰囲気：アメコミ、青空、明るく爽やか、ヒーロー感
- 強度：strong〜extreme
- ターゲット：男性層、ビジネス層、若者〜中年、ポップ好き
- 用途：エネルギッシュだが見やすい、ビジネス系SNS、教育コンテンツ

## カラーパレット（必須HEX指定）

| 役割 | HEXコード | 色名 |
|---|---|---|
| 背景メイン | `#1976D2` | スカイブルー（深め） |
| 背景アクセント | `#42A5F5` | ライトブルー |
| メインカラー | `#FFEB3B` | サンシャインイエロー |
| サブカラー1 | `#FF5252` | レッド |
| サブカラー2 | `#FFFFFF` | ホワイト |
| 強調色 | `#FFEB3B` | イエロー（雷用） |
| カード背景 | `#FFFFFF` | ホワイト |
| カード枠線 | `#000000` | ブラック（コミック枠） |
| メイン文字 | `#000000` | ブラック |
| 文字白 | `#FFFFFF` | ホワイト |

## 装飾要素（必須）

- **雲のシルエット**：白い雲を上下にアメコミ調で配置
- **雷マーク**：⚡を `#FFEB3B` で複数、コーナーや要素間に
- **吹き出し**：アメコミ風の吹き出し（ギザギザ・もこもこ）
- **集中線**：放射状の黒い線、注目要素の周りに
- **コミック枠**：すべてのカードに太い黒枠（コマ割り風）
- **ハーフトーン**：ドットパターンを部分的に

## フォント指定

- **見出し**：超太字、コミックフォント風（Bangers / Comic Sans Bold風）
- **本文**：太字サンセリフ
- **エフェクト**：手描き感のある太字

## 雰囲気キーワード（ChatGPTプロンプト用・英語）

```
"american comic book style, sky blue background with white clouds,
yellow lightning bolts everywhere, comic speech bubbles,
thick black borders on all cards (panel-style), halftone dots pattern,
radial action lines, hero comic aesthetic, bright energetic,
bold contrast, marvel/dc inspired, action packed, dynamic energy,
playful but bold, pop art influence"
```

## 各パターンへの適用ルール

| パターン | このテーマでの装飾 |
|---|---|
| ⑰ タイトル | タイトル文字を太い黒、雷マークを4隅に、雲を上下に |
| ⑲ AGENDA | 各項目を吹き出し型カードに、番号丸は黄色 |
| ⑳ SECTION扉 | 「SECTION 01」をステッカー、メインを白カード+黒枠 |
| ⑤ 2カラム対比 | 左右カードを白+太い黒枠、VSを大きな雷マークと一緒に |
| ⑫ 警告リスト | ⚠は黄色、項目を吹き出し風カードに |
| ⑭ 問いかけ | ？マークを巨大コミック調、集中線で囲む |

## 完全再現プロンプト例（2カラム対比）

```
横長16:9のスライドを1枚作成してください。

【レイアウト】
- パターン⑤ 2カラム対比型
- 上部に「比較」タグ＋メインタイトル
- 中央に左右2つのカード＋中央に大きな「VS」
- 下部にまとめバナー

【デザイン：ブルー×コミック】
- 背景: #1976D2 sky blue with #42A5F5 lighter blue gradient at top
- 背景装飾:
  - White fluffy comic-style clouds at top corners and bottom
  - Yellow #FFEB3B lightning bolts (4-5 pieces) in corners and sides
  - Subtle white halftone dots pattern in background
- カテゴリタグ「比較」: white sticker with thick black border, slight tilt
- メインタイトル: bold black font, white outline for visibility against blue
- 左右2カード:
  - Both cards: white background #FFFFFF, thick 4px black border, comic panel style
  - Left card title bar: red #FF5252
  - Right card title bar: yellow #FFEB3B
  - Items inside: black checkmarks/X marks with text
- 中央「VS」: huge black bold text with yellow lightning effect behind
- まとめバナー: white card with black border at bottom, black text

【テキスト内容】※必ず日本語で表示
- カテゴリタグ: 「比較」
- メインタイトル: 「ロング動画 vs ショート動画」
- 左カード見出し: 「ロング動画（対談動画）」
- 左カード項目: 「× 再生されづらい / × 記憶に残りやすい / × CVに繋がりやすい」
- 右カード見出し: 「ショート動画」
- 右カード項目: 「✓ 再生されやすい / ⚠ 記憶に残りづらい / × リストは増えたとしてもCVに繋がりづらい」
- まとめ: 「→ ショートで記憶に残しロングでCV獲得が最強」

【厳守事項】
- 日本語表示厳守
- 16:9比率
- アメコミの太い黒枠を強調
- 雲・雷・集中線でアクション感を出す
```

## 派生バリエーション提案

- **ブルー×ヒーロー**：マントの羽ばたき・空のグラデを追加
- **ペールブルー×ナチュラル**：彩度を下げて穏やかな水色に
- **ブルー×レトロ**：80年代風グリッド＋ピクセル感
- **ダークブルー×ノワール**：背景を深い夜空に、ノワール感
