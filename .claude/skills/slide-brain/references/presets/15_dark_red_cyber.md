# プリセット15：黒×赤サイバー（テックプレゼン）

参考実例：AIアプリ紹介スライド30枚。漆黒背景＋発光する赤＋テックアイコンによる、AI/SaaS/プロダクト紹介に最適なシャープでエッジィな世界観。

## キャラクター
- 雰囲気：サイバー、テック、AI、プロダクト紹介、シャープ、エッジィ
- 強度：strong〜extreme
- ターゲット：テック層、AI関心層、SaaS購入層、エンジニア、ビジネス層
- 用途：AI・SaaS紹介、プロダクトピッチ、テクニカルセミナー、新サービス発表

## カラーパレット（必須HEX指定）

| 役割 | HEXコード | 色名 |
|---|---|---|
| 背景メイン | `#0A0A0A` | ジェットブラック |
| 背景アクセント | `#1A0F0F` | ダークレッドティント |
| メインアクセント | `#E53E3E` | サイバーレッド |
| サブカラー1 | `#FF1744` | エナジーレッド |
| サブカラー2 | `#FF6B6B` | ライトレッド |
| 強調色 | `#FF0000` | ピュアレッド（発光） |
| カード背景 | `#1A1A1A` | チャコールブラック |
| カード枠線 | `#FF0000` | レッド（発光） |
| メイン文字 | `#FFFFFF` | ホワイト |
| 補助文字 | `#999999` | グレー |
| 強調文字 | `#FF6B6B` | レッド |

## 装飾要素（必須）

- **発光する赤い枠線**：すべてのカードに細い赤の発光ボーダー（2-3px・glow effect）
- **薄いノイズテクスチャ**：背景全体にうっすらノイズ・スキャンライン
- **ヘアラインメッシュ**：背景に細い赤いグリッド or 流線
- **テックアイコン**：シンプルで現代的なライン描画アイコン（赤）
- **角の小さなコーナーマーク**：ターミナル/HUDのような直角コーナー装飾
- **赤いアンダーライン**：見出しの下に短い赤い線
- **小さな番号バッジ**：カテゴリタグや章番号は小さくシャープに

## フォント指定

- **見出し**：太字サンセリフ（Inter Bold / Helvetica Neue Bold）、白に微赤グロウ
- **本文**：レギュラー〜中太字サンセリフ、白
- **数字**：巨大太字、ピュアレッドで強調
- **コード/タグ**：等幅フォント風（Mono、Code風）

## 雰囲気キーワード（ChatGPTプロンプト用・英語）

```
"dark cyber tech presentation, jet black background with red glowing accents,
crimson red and bright red highlights, glowing thin red borders on cards,
subtle noise texture and scan lines, hairline grid mesh in red,
modern line-drawn tech icons in red, terminal HUD corner marks,
sharp clean geometric layouts, futuristic SaaS product launch aesthetic,
sleek edgy modern, AI tech startup pitch deck quality,
silicon valley meets cyberpunk, professional yet edgy,
red text glow on important keywords, monospace font accents,
extreme contrast black and red"
```

## 各パターンへの適用ルール

| パターン | このテーマでの装飾 |
|---|---|
| ⑰ タイトル | 中央に超大型白タイトル＋赤の発光下線、四隅に直角HUDマーク |
| ② 表紙＋3点学び | 各学びを赤枠カードに、番号は赤の小さなバッジ |
| ⑲ AGENDA | 各項目を赤の細い罫線で区切り、番号は赤、シャープに |
| ⑳ SECTION扉 | セクション番号「02/30」のようなページネーション風、メインを白＋赤グロウ |
| ⑤ 2カラム対比 | 左右ともダークカード＋赤枠、VSは赤大型 |
| ③ 3カラムカード | 黒カード＋発光赤枠、アイコンは赤線アート |
| ⑦ プロセスフロー | 矢印は赤の発光、各ステップを黒カード＋赤枠 |
| ⑮ 1点強調 | 中央メッセージを赤枠で囲む、周囲に直角コーナー装飾 |
| ⑥ 数字インパクト | 数字を巨大白＋赤グロウ、最強調は純赤 |
| ㊱ 表 | 罫線を赤、ヘッダー行をダーク＋赤強調 |

## 完全再現プロンプト例（3カラム機能紹介）

```
横長16:9のスライドを1枚作成してください。

【レイアウト】
- パターン㉕ 4カラムカード型 or ⑯ ナンバリング横長カード型
- 上部にメインタイトル
- 中央に複数の機能カード（横並び or 2x3グリッド）
- 各カードにアイコン+機能名+短い説明

【デザイン：黒×赤サイバー】
- 背景: #0A0A0A jet black with very subtle noise texture and scan lines
- 背景装飾:
  - Hairline red grid mesh at 8% opacity
  - Subtle red accent lines flowing diagonally
  - Corner HUD marks (small right-angle brackets) in red #FF0000
- メインタイトル: bold white #FFFFFF text with subtle red glow, with short red underline accent below
- 各カード:
  - Background: #1A1A1A charcoal black
  - Border: 2px glowing red #FF0000 with neon glow effect
  - Icon at top-center: line-art tech icon in red #FF0000
  - Heading: bold white text
  - Body: medium grey #999999 text
  - Small red corner accent on each card
- カード間のスペース: thin red dividing lines

【テキスト内容】※必ず日本語で表示
- タイトル: 「AIアプリで使える主な機能」
- カード1: 「最新AI」「最新モデル搭載」
- カード2: 「画像生成AI」「画像生成」
- カード3: 「Computer Use」「画面操作」
- カード4: 「Memory」「設定・好みを記憶」
- カード5: 「内蔵ブラウザ」「画面操作」
- カード6: 「90+プラグイン」「外部ツール連携」

【厳守事項】
- 日本語表示厳守
- 16:9比率
- 黒×赤の強烈なコントラスト
- 赤い発光感を大切に
- HUD/ターミナル感のある直角装飾
- フォントはモダン・サンセリフ
- テックの洗練さとエッジさを両立
```

## 参考実例のスライド構造分析

このテーマで使われていた30枚の構造（参考）：

| スライド例 | 推奨パターン |
|---|---|
| タイトル「世界一わかりやすい〇〇始め方」 | ⑰ タイトル/プロローグ型 |
| 「結論：〇〇から〇〇へ」 | ⑤ 2カラム対比型（左→右の進化） |
| 「主な機能（6種類）」 | ㉕ 4カラム or ⑯ナンバリング（2x3） |
| 「〇〇とは？」 | ⑨ センタータイトル＋サブ |
| 「従来ツール vs AIツール」 | ⑤ 2カラム対比型 |
| 「料金プラン4種類」 | ㊱ 表/テーブル型 |
| 「最新AIモデルの強み」 | ⑫ 警告/強調リスト型（✓記号） |
| 「ワークフロー4ステップ」 | ⑦ プロセスフロー型 |
| 「インパクト3要素」 | ③ 3カラムカード型（4K・日本語・マルチターン） |
| 「料金プラン段階」 | ㊲ ピラミッド型 or ⑬ナンバリング縦リスト |
| 「始め方3ステップ」 | ⑦ プロセスフロー型 |
| 「よくあるつまずき」 | ⑫ 警告リスト型 |
| 「活用事例」 | ㉕ 4カラムカード型 |
| 「まとめ4選」 | ⑬ ナンバリング縦リスト |

→ **構造は既存50パターンですべてカバー可能**。デザインだけこのプリセットを適用すれば完全再現できます。

## 派生バリエーション提案

- **黒×赤×ホラー**：警告色強化、より緊張感ある雰囲気
- **黒×シアンサイバー**：赤をシアン#00FFFFに変更、未来感強化
- **黒×ネオングリーン**：赤を#39FF14に変更、マトリックス風
- **白×赤クリーン**：背景を白に反転、赤アクセント維持で爽やか
- **黒×ゴールド**：赤を金#FFD700に変更、プレミアム感
