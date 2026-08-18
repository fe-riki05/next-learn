# プリセット46：アイソメトリック×フラットイラスト

斜め俯瞰のアイソメトリックイラスト×フラットデザインで、仕組みや構造を立体的に見せる説明特化デザイン。IT系サービス構成図・ビジネスモデル解説に最適。

## キャラクター
- 雰囲気：整理された、知的、テック、俯瞰的、わかりやすい、クリーン
- 強度：moderate
- ターゲット：IT・SaaS関係者、仕組みを理解したいビジネス層、講座受講生
- 用途：仕組み解説、サービス構成図、ビジネスモデル図解、IT系説明資料、フロー解説

## カラーパレット（必須HEX指定）

| 役割 | HEXコード | 色名 |
|---|---|---|
| 背景メイン | `#F4F7FB` | クラウドホワイト |
| 背景アクセント | `#E6EDF7` | ペールブルーグレー |
| メインカラー | `#3D6CE7` | テックブルー |
| サブカラー1 | `#24C6A8` | ミントティール |
| サブカラー2 | `#8B5CF6` | ソフトバイオレット |
| 強調色 | `#F59E0B` | アンバーオレンジ |
| カード背景 | `#FFFFFF` | ホワイト |
| カード枠線 | `#D8E0EE` | ライトブルーグレー |
| メイン文字 | `#1E2A44` | ダークネイビー |
| 補助文字 | `#64748B` | スレートグレー |

## 装飾要素（必須）

- **アイソメ図**：30度斜め俯瞰のアイソメトリックイラスト（サーバー・PC・建物・人物）を主役に配置
- **フラット立体ブロック**：厚みのある平面ブロックやプラットフォーム状の台座に要素を載せる
- **接続ライン**：要素間を点線や細いラインでつなぎ、データや流れを表現
- **フローティングパーツ**：歯車・グラフ・チャット吹き出しなどの小物を空中に浮かせる
- **ソフトシャドウ**：ブロックやカードの下に淡い影で浮遊感
- **ドットグリッド**：背景に薄いドットグリッドで整然とした空間を演出
- **丸角バッジ**：番号・ラベルはフラットな丸角バッジで統一

## フォント指定

- **見出し**：太めゴシック（Noto Sans JP Bold / Inter Bold風）、ダークネイビー
- **本文**：レギュラーサンセリフ、ダークネイビー
- **アクセント**：テックブルー太字、重要数値はアンバーオレンジ

## 雰囲気キーワード（ChatGPTプロンプト用・英語）

```
"isometric flat design presentation slide, 3d isometric illustration,
tech blue teal and violet palette on light cloud white background,
floating platform blocks with soft shadows, connected dotted lines,
servers laptops gears and chart icons in isometric view,
clean organized SaaS infographic aesthetic, subtle dot grid background,
modern flat vector style, explanatory diagram feel,
crisp readable typography, professional yet friendly"
```

## 各パターンへの適用ルール

| パターン | このテーマでの装飾 |
|---|---|
| ⑰ タイトル | 左にタイトル、右に大きなアイソメイラスト（PC・人・ブロック）、背景にドットグリッド |
| ⑲ AGENDA | 各項目を白カード＋青丸角番号バッジ、右側に小さなアイソメ小物を添える |
| ⑳ SECTION扉 | セクション番号を巨大テックブルー、下にアイソメの台座ブロックを敷く |
| ⑤ 2カラム対比 | 左右をアイソメ台座に載せた対比構図、VSはアンバーの丸角バッジ |
| ⑦ プロセスフロー | 各ステップをアイソメブロックで階段状に配置、点線ラインで接続 |
| ⑮ 1点強調 | 中央メッセージを白カードに、周囲にアイソメ小物を浮遊させて視線を集める |

## 完全再現プロンプト例（サービスの仕組み3層構造）

```
横長16:9のスライドを1枚作成してください。

【レイアウト】
- パターン⑦ プロセスフロー型（アイソメ階段構成）
- 上部にタイトル
- 中央に3つのアイソメトリックブロックを左下→右上へ階段状に配置し、点線でつなぐ
- 下部にまとめの一文

【デザイン：アイソメトリック×フラットイラスト】
- 背景: #F4F7FB cloud white with subtle dot grid and #E6EDF7 pale blue-grey soft shapes
- 背景装飾:
  - Floating isometric gears, chart icons and chat bubbles scattered lightly
  - Soft shadows under every block for floating feel
- タイトル「AI秘書サービスの仕組み」: bold dark navy #1E2A44, 「仕組み」だけ tech blue #3D6CE7
- アイソメブロック×3（階段状）:
  - Step1: isometric platform in tech blue #3D6CE7 with a smartphone illustration
  - Step2: isometric platform in mint teal #24C6A8 with a server/AI illustration
  - Step3: isometric platform in soft violet #8B5CF6 with a calendar/check illustration
  - Each block has a white rounded number badge (1/2/3) with dark navy text
  - Dotted connection lines between blocks
- 各ブロック横に短い日本語ラベルを白カード #FFFFFF（枠線 #D8E0EE）で配置
- まとめ: amber #F59E0B rounded band with white bold text

【テキスト内容】※必ず日本語で表示
- タイトル: 「AI秘書サービスの仕組み」
- ステップ1: 「LINEで話しかける」
- ステップ2: 「AIが内容を整理」
- ステップ3: 「予定とタスクに自動登録」
- まとめ: 「入力はLINEだけ。あとは全部おまかせ」

【厳守事項】
- 日本語表示厳守
- 16:9比率
- 文字は読みやすく、イラストと文字を重ねない
- アイソメの角度は統一し、整然と配置する
- 色は4色以内に抑えて情報の対応関係を明確にする
```

## 派生バリエーション提案

- **アイソメ×ダークテック**：背景をダークネイビーに変えてネオン発光ライン追加
- **アイソメ×パステル**：彩度を落として柔らかい説明系、教育・子育て向け
- **アイソメ×都市**：建物・街ブロック中心にして不動産・地域ビジネス向け
- **フラット2D図解**：アイソメをやめて真横フラット図解に、よりシンプルな資料向け
