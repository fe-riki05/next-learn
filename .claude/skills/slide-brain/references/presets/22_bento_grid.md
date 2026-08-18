# プリセット22：ベントーグリッド×ミニマル

Apple風のモジュラーなカードグリッドで情報を整理するミニマルデザイン。大小の角丸カードを弁当箱のように敷き詰め、広い余白と静かな配色で「整理された知性」を演出する。

## キャラクター
- 雰囲気：整然、上質、静けさ、信頼感、プロダクト感
- 強度：subtle
- ターゲット：プロダクト検討層、デザイン感度の高いビジネス層、IT企業
- 用途：プロダクト紹介、機能一覧、サービス比較、アップデート発表資料

## カラーパレット（必須HEX指定）

| 役割 | HEXコード | 色名 |
|---|---|---|
| 背景メイン | `#F5F5F7` | アップルグレー |
| 背景アクセント | `#FFFFFF` | ピュアホワイト |
| メインカラー | `#0071E3` | プロダクトブルー |
| サブカラー1 | `#1D1D1F` | グラファイト |
| サブカラー2 | `#86868B` | ニュートラルグレー |
| 強調色 | `#0071E3` | ブルー |
| カード背景 | `#FFFFFF` | ホワイト |
| カード枠線 | `#E8E8ED` | ヘアライングレー |
| メイン文字 | `#1D1D1F` | ほぼ黒 |
| 補助文字 | `#6E6E73` | ミディアムグレー |

## 装飾要素（必須）

- **ベントーグリッド**：大小の角丸カード（角丸20px前後）を隙間均等に敷き詰める。1枚だけ大きくして主役を作る
- **ヒーローカード**：グリッド内の最大カードに最重要情報＋大きな数字や図を入れる
- **ヘアライン枠**：カードは影を使わず、極細のグレー枠線か背景色差だけで区切る
- **ミニアイコン**：各カード左上に線画スタイルの小さなアイコンを1つずつ
- **巨大数字**：数値カードでは数字を超大型グラファイト太字、単位は小さく
- **反転カード**：1枚だけグラファイト背景×白文字のカードを混ぜて視線を作る
- **たっぷり余白**：カード内外に十分なパディング。要素同士を絶対に詰めない

## フォント指定

- **見出し**：セミボールド〜ボールドのサンセリフ、グラファイト（SF Pro風 / Noto Sans JP Medium〜Bold）
- **本文**：レギュラーサンセリフ、グラファイト
- **アクセント**：ブルーのミディアムウェイト、リンク風の控えめな強調

## 雰囲気キーワード（ChatGPTプロンプト用・英語）

```
"bento grid layout presentation, Apple keynote style,
modular rounded rectangle cards on light grey #F5F5F7 background,
one large hero card with smaller cards around it,
generous white space, hairline borders, no drop shadows,
minimal line icons, huge graphite numerals,
one inverted dark card for contrast, product launch aesthetic,
calm premium minimalism, precise alignment, quiet confidence"
```

## 各パターンへの適用ルール

| パターン | このテーマでの装飾 |
|---|---|
| ⑰ タイトル | 広い余白の中央にグラファイト太字タイトル、下に小さなベントーカード3枚をプレビュー的に |
| ⑲ AGENDA | 項目を同サイズの角丸カードでグリッド状に並べ、番号はブルーの細字 |
| ⑳ SECTION扉 | 1枚の巨大ヒーローカードにセクション番号と見出しのみ、他は余白 |
| ⑤ 2カラム対比 | 白カードと反転グラファイトカードを左右に並べて対比、VSは置かず配色差で見せる |
| ⑦ プロセスフロー | 同サイズカードを横に並べ、間は細いグレー矢印。番号はカード左上に小さく |
| ⑮ 1点強調 | 中央のヒーローカード1枚に巨大数字＋一文のみ。周囲は小カードで補足 |

## 完全再現プロンプト例（家計管理アプリの主要機能）

```
横長16:9のスライドを1枚作成してください。

【レイアウト】
- パターン③ 3カラムカード型の発展形（ベントーグリッド）
- 上部にタイトル
- 中央に大1枚＋小4枚のベントーグリッド
- 左の大カードが主役、右に2×2の小カード

【デザイン：ベントーグリッド×ミニマル】
- 背景: light grey #F5F5F7, no decorative shapes
- グリッド:
  - Rounded rectangle cards (corner radius ~20px), even gaps
  - White #FFFFFF cards with hairline #E8E8ED borders, no shadows
  - Left hero card is double size
  - One of the small cards is inverted: graphite #1D1D1F background
    with white text
- タイトル「家計管理アプリの主要機能」: semibold graphite #1D1D1F
  sans-serif, left-aligned, small blue #0071E3 label above
- 大カード（主役）:
  - Huge graphite numeral「3秒」+ small unit text
  - Minimal line icon top-left, blue #0071E3 accent line under heading
- 小カード4枚:
  - Each with one minimal line icon, short bold heading,
    one line of grey #6E6E73 body text
- 全体: generous padding inside and outside every card,
  precise grid alignment

【テキスト内容】※必ず日本語で表示
- タイトル: 「家計管理アプリの主要機能」
- ラベル: 「FEATURES」
- 大カード: 「3秒」「レシート撮影で自動記録」
- 小カード1: 「自動仕分け」「費目をAIが分類」
- 小カード2: 「予算アラート」「使いすぎを事前通知」
- 小カード3: 「資産グラフ」「増減がひと目でわかる」
- 小カード4（反転）: 「銀行連携」「口座もカードも一元管理」

【厳守事項】
- 日本語表示厳守
- 16:9比率
- 文字は読みやすく（グレー文字も背景との十分なコントラストを保つ）
- 影・グラデーション・派手な装飾は使わない
- 余白を最優先し、カード内に要素を詰め込まない
```

## 派生バリエーション提案

- **ベントー×ダーク**：背景を黒、カードをダークグレーにしたダークモード版
- **ベントー×カラフル**：各カード背景を淡いパステルで塗り分け、親しみやすく
- **ベントー×写真**：数枚のカードを写真フルブリードにして製品ビジュアル重視に
- **ベントー×データ**：全カードを数字・グラフ中心にしたKPIダッシュボード風に
