# プリセット26：グラスモーフィズム×フロスト

深いブルー〜バイオレットのグラデーション背景に、すりガラスの半透明カードを重ねるモダンUIデザイン。ぼかし・細い白枠・透明感で、クールで洗練されたビジネス感を演出する。

## キャラクター
- 雰囲気：クール、透明感、モダンUI、洗練、都会的
- 強度：moderate
- ターゲット：IT系ビジネス層、SaaS検討企業、モダンなブランドを好む層
- 用途：クール系ビジネスプレゼン、SaaS・アプリUI紹介、サービス提案資料、デジタル系セミナー

## カラーパレット（必須HEX指定）

| 役割 | HEXコード | 色名 |
|---|---|---|
| 背景メイン | `#1E2A78` | ディープブルー |
| 背景アクセント | `#6D28D9` | グラデーションバイオレット |
| メインカラー | `#60A5FA` | スカイブルー |
| サブカラー1 | `#A78BFA` | ソフトバイオレット |
| サブカラー2 | `#22D3EE` | アクアシアン |
| 強調色 | `#7DD3FC` | ライトスカイ |
| カード背景 | `#46549E` | フロストブルー（白15%オーバーレイの見え色） |
| カード枠線 | `#FFFFFF` | ホワイト（不透明度60%・1px細枠） |
| メイン文字 | `#FFFFFF` | ピュアホワイト |
| 補助文字 | `#C7D2FE` | ペールペリウィンクル |

## 装飾要素（必須）

- **フロストガラスカード**：白15%程度の半透明＋背景ぼかし（backdrop blur）＋細い白枠＋大きめ角丸のカード
- **グラデーション背景**：ディープブルー→バイオレットの斜めグラデーションに、ぼかした色の玉を2〜3個浮かべる
- **ガラスのハイライト**：カード上辺に細い白のハイライトラインを入れ、ガラスの反射を表現
- **浮遊ガラス円**：小さな半透明のガラス円盤を背景に浮かせて奥行きを出す
- **細線アイコン**：白1.5px程度のラインアイコンで統一。塗りつぶしアイコンは使わない
- **ソフトドロップシャドウ**：カードの下に青黒の柔らかい影を敷き、浮遊感を出す
- **グラスバッジ番号**：番号を小さなすりガラス円＋白文字で表示

## フォント指定

- **見出し**：モダンな太字サンセリフ、白（Noto Sans JP Bold / Inter Bold）
- **本文**：レギュラーサンセリフ、白〜ペールペリウィンクル
- **アクセント**：ライトスカイのセミボールド、数字はやや大きく

## 雰囲気キーワード（ChatGPTプロンプト用・英語）

```
"glassmorphism presentation slide, frosted glass translucent cards,
deep blue to violet gradient background with blurred color orbs,
backdrop blur effect, thin 1px white borders, large rounded corners,
subtle top-edge glass highlights, floating translucent discs,
soft deep shadows for elevation, white line icons,
modern UI design aesthetic, cool professional tech branding,
clean sans-serif white typography, airy and sophisticated"
```

## 各パターンへの適用ルール

| パターン | このテーマでの装飾 |
|---|---|
| ⑰ タイトル | グラデ背景＋ぼかし色玉、中央に大型フロストカードを1枚置きタイトルを載せる |
| ⑲ AGENDA | 項目を横長ガラスカードで縦に並べ、番号はグラスバッジ |
| ⑳ SECTION扉 | 章番号を巨大な半透明白文字にし、手前に小さなガラスカードで章題 |
| ⑤ 2カラム対比 | 2枚のガラスカードを左右に、左をブルー玉・右をバイオレット玉の背景で色分け |
| ⑦ プロセスフロー | ステップをガラスカードで横に並べ、間は白60%の細い矢印でつなぐ |
| ⑮ 1点強調 | 特大フロストカード1枚に一文だけ載せ、背後にぼかし色玉を集中させる |

## 完全再現プロンプト例（業務効率化サービスの強み）

```
横長16:9のスライドを1枚作成してください。

【レイアウト】
- パターン⑩ タイトル＋3点リスト型
- 上部にタイトル
- 中央に3つの横並びガラスカード
- 下部にまとめの一文

【デザイン：グラスモーフィズム×フロスト】
- 背景: diagonal gradient from deep blue #1E2A78 to violet #6D28D9
- 背景装飾:
  - 2-3 large blurred glowing orbs in #60A5FA and #A78BFA
  - Small floating translucent glass discs
- タイトル「選ばれる3つの理由」: bold white #FFFFFF sans-serif,
  「3つ」だけ light sky #7DD3FC
- 3つのガラスカード:
  - Frosted glass effect: white 15% translucent fill,
    backdrop blur, thin 1px white 60% border, large rounded corners
  - Thin white highlight line on the top edge of each card
  - Soft dark blue shadow beneath each card
  - Small frosted glass circle badges 01 / 02 / 03 in white text
  - One white 1.5px line icon per card (clock / shield / chart)
  - White bold heading + pale periwinkle #C7D2FE body text
- まとめ at bottom: white bold text on a slim horizontal
  frosted glass bar

【テキスト内容】※必ず日本語で表示
- タイトル: 「選ばれる3つの理由」
- カード1: 「導入が速い」「最短1日で使い始められる」
- カード2: 「安心のセキュリティ」「大手企業の導入実績多数」
- カード3: 「成果が見える」「効果をダッシュボードで確認」
- まとめ: 「はじめやすく、続けやすく、成果が出る」

【厳守事項】
- 日本語表示厳守
- 16:9比率
- 文字は読みやすく（ガラスカード上でも白文字のコントラストを確保、ぼかしは文字の背後を濁らせない）
- 枠線は細く繊細に。太枠・濃い枠は使わない
- 透明感を最優先し、不透明なベタ塗りカードにしない
```

## 派生バリエーション提案

- **グラス×ライト**：白〜淡グレー背景に白ガラスを重ねる明るいオフィス向け版
- **グラス×ダークミニマル**：背景をほぼ黒にし、色玉を1色だけにした硬派なSaaS版
- **グラス×オーロラ**：背景をプリセット20のオーロラグラデにした最新トレンド融合版
- **グラス×ゴールド**：枠線と強調をシャンパンゴールドに替えた高級サービス版
