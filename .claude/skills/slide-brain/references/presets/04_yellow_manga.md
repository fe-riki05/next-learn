# プリセット04：イエロー×マンガ（漫画・爆発・集中線）

参考実例：30枚スライドのイエロー版。明るい黄色＋黒＋爆発マーク＋漫画的演出のインパクト系。

## キャラクター
- 雰囲気：少年漫画、爆発、勢い、エネルギッシュ
- 強度：extreme
- ターゲット：男性層、若者、エンタメ好き
- 用途：注目集め、勢い、楽しいコンテンツ、情報量MAX

## カラーパレット（必須HEX指定）

| 役割 | HEXコード | 色名 |
|---|---|---|
| 背景メイン | `#FFD600` | サンシャインイエロー |
| 背景アクセント | `#FFEB3B` | ライトイエロー |
| メインカラー | `#000000` | ブラック |
| サブカラー1 | `#FF1744` | ヴィヴィッドレッド |
| サブカラー2 | `#FFFFFF` | ホワイト |
| 強調色 | `#FF1744` | レッド |
| カード背景 | `#FFFFFF` | ホワイト |
| カード枠線 | `#000000` | ブラック（太め） |
| メイン文字 | `#000000` | ブラック |

## 装飾要素（必須）

- **爆発マーク**：黒の星型・ギザギザ爆発を背景や要素周りに多数
- **集中線**：放射状の黒い線、注目要素の周り
- **散らし英文字**：「STRATEGY」「POINT」「METHOD」を背景にウォーターマーク的に薄く
- **コミック効果文字**：「BOOM!」「BAM!」「POW!」「DOKAN!」風
- **黒い斜めライン**：背景に黒い斜めストライプを部分的に
- **手描き感の囲み**：要素の重要部分を手描き風の丸で囲む

## フォント指定

- **見出し**：超太字、漫画タイトル風（Impact / 影付き太字）
- **本文**：太字サンセリフ、黒
- **エフェクト**：手描きラフな太字

## 雰囲気キーワード（ChatGPTプロンプト用・英語）

```
"japanese manga aesthetic, bright yellow background with black accents,
black star-shaped explosion bursts everywhere, radial speed lines,
scattered watermark english text in background ('STRATEGY' 'POINT' 'METHOD') at low opacity,
comic effect text like 'BOOM' 'BAM' 'POW', diagonal black stripes,
shonen manga energy, action-packed, dense information, maximalist,
bold thick borders, hand-drawn circle highlights, attention-grabbing"
```

## 各パターンへの適用ルール

| パターン | このテーマでの装飾 |
|---|---|
| ⑰ タイトル | タイトルを巨大黒文字、爆発マークを背景に複数 |
| ⑲ AGENDA | 各項目を白カード+太い黒枠、番号は赤丸 |
| ⑳ SECTION扉 | 「02」を超巨大爆発マーク内に配置、メインタイトルを下に |
| ⑤ 2カラム対比 | 左右白カード+太黒枠、VSを巨大爆発マークで |
| ⑫ 警告リスト | ⚠を黒、項目は白カード、背景に集中線 |
| ⑮ 1点強調 | 中央メッセージを巨大爆発マーク内に、周囲に集中線 |

## 完全再現プロンプト例（SECTION扉）

```
横長16:9のスライドを1枚作成してください。

【レイアウト】
- パターン⑳SECTION扉型
- 中央上に「02」のような番号
- 中央に大型タイトル
- 下部にサブタイトル

【デザイン：イエロー×マンガ】
- 背景: #FFD600 bright sunshine yellow
- 背景装飾:
  - Black star-shaped explosion bursts (3-5 pieces) scattered in corners
  - Subtle diagonal black stripes pattern at 10% opacity
  - Watermark english text: "STRATEGY" "POINT" "METHOD" "STRATEGY" scattered at 15% opacity in background, varying sizes
  - Radial black speed lines emanating from center title
- 「02」: huge red #FF1744 number inside a black star burst
- メインタイトル「伸びるチャンネルを作る方法」: massive bold black font with red shadow, slight 3D effect, "STRATEGY" tag in red corner banner
- サブタイトル: black bold text on white rectangle with thick black border
- 装飾: comic effect "BOOM!" or "DOKAN!" in red outlined black bubble nearby
- 全体雰囲気: shonen manga power-up scene, dramatic and explosive

【テキスト内容】※必ず日本語で表示
- 番号: 「02」
- メインタイトル: 「伸びるチャンネルを作る方法」
- サブタイトル: 「ロングテール動画の重要性」
- 装飾英文字背景: 「STRATEGY」「POINT」「METHOD」（背景装飾のみ）

【厳守事項】
- スライド内本文は必ず日本語
- 16:9比率
- 漫画の爆発感を最大限に
- 集中線で注目を中央タイトルに集める
- 散らし英文字は装飾として薄く
```

## 派生バリエーション提案

- **イエロー×レトロ70s**：爆発を花柄に、サイケな波模様
- **イエロー×ポップ**：爆発を減らして丸みのあるポップに
- **マスタード×ヴィンテージ**：彩度を下げて落ち着いた黄土色に
- **イエロー×ホラー**：黒を増量して闇感、警告色強化
