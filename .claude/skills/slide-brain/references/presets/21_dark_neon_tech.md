# プリセット21：ダークモード×ネオンアクセント

漆黒に近いダーク背景に、シアンとライムのネオン発光アクセントを効かせたエンジニア好みのテックデザイン。プリセット15（黒×赤サイバー）と違い赤は一切使わず、シアン×ライムで差別化する。

## キャラクター
- 雰囲気：先鋭的、テック、発光感、集中、ハッカー的クールさ
- 強度：strong
- ターゲット：エンジニア、SaaS利用企業、AI学習者、開発者コミュニティ
- 用途：SaaSピッチ、エンジニア向け勉強会、AI講座、技術カンファレンス資料

## カラーパレット（必須HEX指定）

| 役割 | HEXコード | 色名 |
|---|---|---|
| 背景メイン | `#0A0E12` | リッチブラック |
| 背景アクセント | `#101820` | ダークスレート |
| メインカラー | `#22D3EE` | ネオンシアン |
| サブカラー1 | `#A3E635` | ネオンライム |
| サブカラー2 | `#334155` | スレートグレー |
| 強調色 | `#67E8F9` | ライトシアン |
| カード背景 | `#111827` | ダークカード |
| カード枠線 | `#164E63` | ディープシアンボーダー |
| メイン文字 | `#F1F5F9` | オフホワイト |
| 補助文字 | `#94A3B8` | クールグレー |

## 装飾要素（必須）

- **ネオングロー枠**：重要カードの枠線をシアンの発光ライン（外側にぼかし光）で囲む
- **グリッド背景**：ごく薄いスレートグレーの正方形グリッドを背景に敷く
- **ターミナル風カード**：コードエディタ風の黒カード（上部に3つの丸ボタン）を情報枠に使う
- **ライムアンダーライン**：キーワードの下にライム色の太いマーカー線
- **等幅フォント数字**：数値・コードはモノスペース体＋シアン発光で表示
- **回路ライン**：直角に曲がる細い配線風ラインを背景の隅に走らせる
- **カーソル点滅風装飾**：見出し末尾にライムの縦棒「▍」をカーソル風に添える

## フォント指定

- **見出し**：太字サンセリフ、白（Noto Sans JP Bold / Space Grotesk風）
- **本文**：レギュラーサンセリフ、オフホワイト
- **アクセント**：等幅フォント（JetBrains Mono / Roboto Mono風）、シアンまたはライム発光

## 雰囲気キーワード（ChatGPTプロンプト用・英語）

```
"dark mode tech presentation, near-black background #0A0E12,
neon cyan and lime green glowing accents, no red anywhere,
subtle grid pattern, terminal window style cards,
circuit board thin lines in corners, monospace code typography,
glowing borders with soft bloom, developer conference aesthetic,
SaaS pitch deck for engineers, sharp and focused,
high contrast readable text, futuristic hacker-clean style"
```

## 各パターンへの適用ルール

| パターン | このテーマでの装飾 |
|---|---|
| ⑰ タイトル | 黒背景＋薄グリッド、タイトル白太字、キーワードにシアングロー＋末尾ライムカーソル |
| ⑲ AGENDA | ターミナル風カードに項目を列挙、番号は等幅フォント＋シアン発光 |
| ⑳ SECTION扉 | セクション番号を巨大シアン発光文字、背景隅に回路ライン |
| ⑤ 2カラム対比 | 左カードをシアン枠、右カードをライム枠で発光させ色対比、VSは白太字 |
| ⑦ プロセスフロー | 矢印を回路ライン風の直角シアンライン、ステップはダークカード＋発光番号 |
| ⑮ 1点強調 | 中央メッセージをネオングロー枠で囲み、下にライムアンダーライン |

## 完全再現プロンプト例（AI開発を高速化する3ステップ）

```
横長16:9のスライドを1枚作成してください。

【レイアウト】
- パターン⑦ プロセスフロー型
- 上部にタイトル
- 中央に3つのステップカードを左→右へ矢印でつなぐ
- 下部にまとめの一文

【デザイン：ダークモード×ネオンアクセント】
- 背景: rich black #0A0E12 with subtle #101820 slate areas
- 背景装飾:
  - Very faint slate grey #334155 square grid pattern
  - Thin circuit-board style lines with right angles in top-right corner
  - Soft cyan glow bloom behind the title
- タイトル「AI開発を高速化する3ステップ」: bold white #F1F5F9 sans-serif,
  「3ステップ」だけ neon cyan #22D3EE glowing text,
  末尾に small lime #A3E635 cursor bar「▍」
- 3つのステップカード:
  - Dark #111827 terminal-style cards with three small dots at top
  - Card borders glowing cyan #164E63 → #22D3EE
  - Step numbers 01 / 02 / 03 in monospace font, cyan glow
  - White bold heading + cool grey #94A3B8 body text
- 矢印: right-angle circuit-style cyan #22D3EE lines connecting cards
- まとめ at bottom: white bold text with lime #A3E635 thick underline
  below the key phrase

【テキスト内容】※必ず日本語で表示
- タイトル: 「AI開発を高速化する3ステップ」
- ステップ1: 「要件を言語化」「やりたいことを文章にする」
- ステップ2: 「AIに実装させる」「コードはAIが書く」
- ステップ3: 「人間がレビュー」「品質チェックだけ人がやる」
- まとめ: 「書く時間を減らして、考える時間を増やす」

【厳守事項】
- 日本語表示厳守
- 16:9比率
- 赤は一切使わない（シアン×ライムのみ）
- 文字は読みやすく（発光は文字の視認性を邪魔しない強さに抑える）
- ネオンは要所のみ、画面全体を光らせない
```

## 派生バリエーション提案

- **ネオン×パープル**：ライムをパープルに替え、ゲーミング・エンタメ系向けに
- **ネオン×モノクロ**：発光色をシアン1色に絞り、より硬派なエンジニア向けに
- **ネオン×ホワイトモード**：白背景＋シアン/ライムのアクセントで昼型プレゼン版に
- **ネオン×マトリックス**：ライム主体＋縦に流れるコード風装飾でハッカー感を最大化
