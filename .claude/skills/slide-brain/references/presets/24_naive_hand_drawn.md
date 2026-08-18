# プリセット24：手書き×ナイーブアート

子どもの落書きのような不完全な線とゆるいイラストに、整ったタイポグラフィを組み合わせるデザイン。あえて上手く描かないことで、親近感と人間味を最大化する。

## キャラクター
- 雰囲気：親近感、人間味、ゆるさ、あたたかさ、肩の力が抜けた正直さ
- 強度：moderate
- ターゲット：一般生活者、SNSフォロワー、初心者層、エッセイ読者
- 用途：エッセイ系コンテンツ、体験談スライド、初心者向け講座、SNSカルーセル

## カラーパレット（必須HEX指定）

| 役割 | HEXコード | 色名 |
|---|---|---|
| 背景メイン | `#FFF8E7` | クリームペーパー |
| 背景アクセント | `#FDEFD2` | ライトバター |
| メインカラー | `#E8604C` | クレヨンレッド |
| サブカラー1 | `#5B8DEF` | クレヨンブルー |
| サブカラー2 | `#F7C948` | クレヨンイエロー |
| 強調色 | `#E8604C` | クレヨンレッド |
| カード背景 | `#FFFFFF` | ホワイト |
| カード枠線 | `#2B2B2B` | クレヨンブラック |
| メイン文字 | `#2B2B2B` | クレヨンブラック |
| 補助文字 | `#8A8578` | ペールブラウン |

## 装飾要素（必須）

- **よれた手描き枠**：カードの枠線を定規を使わない波打つ黒線で描く（二重になったり途切れたりしてよい）
- **ゆるいイラスト**：棒人間・へたうまな顔・ぐにゃっとした矢印など、子どもの落書き風の単純な絵
- **クレヨン塗りマーカー**：キーワードの背景をクレヨンではみ出して塗ったような黄色マーカーに
- **手描き下線と丸**：強調は波線の下線や、ぐるっと囲む赤いよれた丸で
- **落書きアイコン**：星・ハート・電球・音符などを線画落書きで余白に散らす
- **セロテープ風**：カードや写真の角に半透明のテープを貼ったような装飾
- **整ったタイポとの対比**：本文・見出しはあえてきれいなゴシック体にして、絵のゆるさを引き立てる

## フォント指定

- **見出し**：整った太字ゴシック（Noto Sans JP Bold）※あえて手書きフォントにしない
- **本文**：レギュラーゴシック、クレヨンブラック
- **アクセント**：手書き風フォント（Yusei Magic / Klee One風）を吹き出しやツッコミにだけ使用

## 雰囲気キーワード（ChatGPTプロンプト用・英語）

```
"naive art hand-drawn slide, childlike doodle illustrations,
imperfect wobbly black crayon lines, stick figures,
cream paper background #FFF8E7, crayon texture marker highlights,
scribbled circles and wavy underlines for emphasis,
washi tape corners, doodle stars and lightbulbs,
contrast between messy drawings and clean modern typography,
warm honest friendly essay aesthetic, charming imperfection"
```

## 各パターンへの適用ルール

| パターン | このテーマでの装飾 |
|---|---|
| ⑰ タイトル | 整った太字タイトル＋周囲に落書き星と棒人間、タイトルの一語をクレヨン黄マーカー |
| ⑲ AGENDA | 項目をよれた手描き枠カードで並べ、番号は赤いよれた丸＋手描き数字風 |
| ⑳ SECTION扉 | 章番号をぐるっと赤丸で囲み、横にへたうまイラストを1体添える |
| ⑤ 2カラム対比 | 左右を手描き枠で分け、左に困り顔・右に笑顔の棒人間、VSはぐにゃ矢印 |
| ⑦ プロセスフロー | ステップをぐにゃっとした手描き矢印でつなぎ、各枠はテープ留め風カード |
| ⑮ 1点強調 | 中央メッセージに波線下線＋周囲を落書きアイコンで賑やかに囲む |

## 完全再現プロンプト例（貯金が続かない理由）

```
横長16:9のスライドを1枚作成してください。

【レイアウト】
- パターン⑤ 2カラム対比型
- 上部にタイトル
- 中央に左右2つの手描き枠カード
- 下部にまとめの一文

【デザイン：手書き×ナイーブアート】
- 背景: cream paper #FFF8E7 with subtle #FDEFD2 texture
- 装飾:
  - Wobbly imperfect hand-drawn black #2B2B2B crayon frames
    around both cards (lines may overlap or break)
  - Doodle stars, a lightbulb and a scribbled heart in margins
  - Semi-transparent tape strips on card corners
- タイトル「貯金が続かない理由」: clean bold gothic #2B2B2B,
  「理由」の背景に crayon yellow #F7C948 marker,
  はみ出した塗りムラのある手塗り感
- 左カード（うまくいかない人）:
  - Simple stick figure with a troubled face, drawn childishly
  - Short text in clean gothic + red #E8604C scribbled circle
    around the key word
- 右カード（うまくいく人）:
  - Smiling stick figure with small coins doodle
  - Key word underlined with wavy blue #5B8DEF hand-drawn line
- 中央: squiggly hand-drawn arrow from left to right
- まとめ at bottom: clean bold text, key phrase circled in
  wobbly red #E8604C crayon line

【テキスト内容】※必ず日本語で表示
- タイトル: 「貯金が続かない理由」
- 左カード: 「余ったら貯める」「→ 余らないので貯まらない」
- 右カード: 「先に貯めて残りで暮らす」「→ 自動的に貯まる」
- まとめ: 「順番を変えるだけで、貯金は続く」

【厳守事項】
- 日本語表示厳守
- 16:9比率
- 文字は読みやすく（本文・見出しは整ったフォント、手書きは装飾のみ）
- 絵は上手く描かない。子どもの落書きレベルのゆるさを保つ
- 色はクレヨン3色（赤・青・黄）＋黒に絞る
```

## 派生バリエーション提案

- **ナイーブ×ノート**：背景を罫線ノート風にして、勉強メモ・授業ノート感を出す
- **ナイーブ×黒板**：黒板緑の背景×白チョーク線に反転し、先生キャラの発信向けに
- **ナイーブ×パステル**：クレヨン3色を淡いパステルに替え、育児・暮らし系に寄せる
- **ナイーブ×コラージュ**：切り抜き紙・マステ・写真を重ねた手作りスクラップブック風に
