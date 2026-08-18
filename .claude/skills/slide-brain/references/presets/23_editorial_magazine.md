# プリセット23：エディトリアル×雑誌風

高級誌・ファッション誌の誌面をそのままスライドにしたデザイン。セリフ体の大見出し、非対称グリッド、大きな引用、紙のような広い余白で「読ませる」ページを作る。

## キャラクター
- 雰囲気：知的、上質、静謐、文芸的、editorialな緊張感
- 強度：moderate
- ターゲット：ブランド志向の経営者、クリエイター、感度の高い読者層
- 用途：ブランディング資料、思想・理念系コンテンツ、コンセプトブック、エッセイ型プレゼン

## カラーパレット（必須HEX指定）

| 役割 | HEXコード | 色名 |
|---|---|---|
| 背景メイン | `#FAF7F2` | ペーパーホワイト |
| 背景アクセント | `#F0EAE0` | エクリュ |
| メインカラー | `#1A1A1A` | インクブラック |
| サブカラー1 | `#9A3B2E` | ブリックレッド |
| サブカラー2 | `#6B5D4F` | ウォームトープ |
| 強調色 | `#9A3B2E` | ブリックレッド |
| カード背景 | `#FFFFFF` | ホワイト |
| カード枠線 | `#D8CFC0` | サンドベージュ |
| メイン文字 | `#1A1A1A` | インクブラック |
| 補助文字 | `#7A7266` | グレージュ |

## 装飾要素（必須）

- **巨大セリフ見出し**：明朝体／セリフ体の特大見出しを左右どちらかに寄せて非対称に置く
- **ドロップキャップ**：本文の頭文字を3行分の大きさで飾る雑誌の常套手法
- **プルクオート**：大きな引用文をセリフ体イタリック＋ブリックレッドの引用符で独立配置
- **細罫と欧文キャプション**：極細の水平罫線＋小さな英字キャプション（ページ番号・号数風）
- **非対称カラム**：本文を2:1や1:2の不均等カラムに分け、片側を余白として残す
- **縦書きアクセント**：日本語の短いフレーズを1行だけ縦書きで端に添える
- **写真の裁ち落とし**：モノトーン写真をページ端まで裁ち落とし、余白と対比させる

## フォント指定

- **見出し**：太めの明朝体／セリフ体（游明朝 Demibold / Noto Serif JP Bold / Didot風）
- **本文**：細めの明朝体または上品なサンセリフ、インクブラック
- **アクセント**：セリフ体イタリックの欧文（Playfair Display Italic風）、ブリックレッド

## 雰囲気キーワード（ChatGPTプロンプト用・英語）

```
"editorial magazine layout slide, high-end fashion magazine spread,
warm paper white background #FAF7F2, huge serif headline,
asymmetric grid with generous negative space,
large pull quote with oversized quotation marks,
thin hairline rules, small uppercase captions like page numbers,
drop cap, monochrome photography bleeding off the edge,
literary and sophisticated, Kinfolk and Vogue aesthetic,
quiet luxury, refined typography-driven design"
```

## 各パターンへの適用ルール

| パターン | このテーマでの装飾 |
|---|---|
| ⑰ タイトル | 左2/3に特大セリフタイトル、右1/3は余白＋小さな欧文キャプション、下部に細罫 |
| ⑲ AGENDA | 目次を雑誌のCONTENTSページ風に。番号はセリフ体、項目間に極細罫線 |
| ⑳ SECTION扉 | 章番号を特大セリフ数字で端に置き、章題は小さく、余白を最大に取る |
| ⑤ 2カラム対比 | 不均等2カラムで対比。左を本文組み、右をプルクオートで要約 |
| ⑦ プロセスフロー | 矢印を使わず、細罫で区切った横組みステップ＋セリフ体番号で静かに流す |
| ⑮ 1点強調 | 中央に巨大プルクオート1つ。引用符をブリックレッドで特大に |

## 完全再現プロンプト例（お金と自由についての一節）

```
横長16:9のスライドを1枚作成してください。

【レイアウト】
- パターン⑮ 1点強調型（プルクオート仕立て）
- 中央やや左に巨大な引用文
- 右端に補足の短い本文カラム
- 上下に細い罫線と欧文キャプション

【デザイン：エディトリアル×雑誌風】
- 背景: warm paper white #FAF7F2, subtle ecru #F0EAE0 tone in margins
- 装飾:
  - Oversized serif quotation mark in brick red #9A3B2E, top-left
  - Thin hairline rules #D8CFC0 across top and bottom
  - Small uppercase English caption top-right:「CHAPTER 02 — MONEY」
  - One short vertical Japanese phrase on the far right edge
- 引用文: huge Japanese Mincho serif #1A1A1A, 3行組み,
  ゆったりした行間, asymmetric placement (center-left)
- キーワード「自由」only in brick red #9A3B2E
- 右カラム: narrow column of small serif body text #7A7266,
  first letter enlarged as drop cap
- 下部: tiny page-number style caption「— 12 —」centered

【テキスト内容】※必ず日本語で表示
- 引用文: 「お金を貯める目的は、贅沢ではなく“選べる自由”を手に入れることだ。」
- 縦書きアクセント: 「静かに、豊かに。」
- 右カラム本文: 「貯蓄とは我慢の記録ではない。将来の自分に選択肢を渡す行為である。数字の先にある暮らしを想像できた人から、家計は変わりはじめる。」
- キャプション: 「CHAPTER 02 — MONEY」「— 12 —」

【厳守事項】
- 日本語表示厳守
- 16:9比率
- 文字は読みやすく（細い書体でも背景との濃度差を確保する）
- 余白を恐れず、要素は少なく大きく
- 装飾色はブリックレッド1色に抑え、多色にしない
```

## 派生バリエーション提案

- **エディトリアル×モノクロ**：赤も抜いた完全白黒で、より硬質な文芸誌風に
- **エディトリアル×ネイビー**：アクセントを深紺に替え、ビジネス誌・経済誌の趣に
- **エディトリアル×アーカイブ**：紙を古紙色に、書体をクラシカルにして歴史・回顧特集風に
- **エディトリアル×モード**：黒背景×白セリフに反転し、ハイファッションのモード誌風に
