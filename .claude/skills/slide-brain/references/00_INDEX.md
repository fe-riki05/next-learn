# スライド作成ナレッジベース

スライド構成スキル `slide-brain` の参照ライブラリ。

## ファイル構成

| ファイル | 内容 |
|---|---|
| `01_構成パターン辞典.md` | 全60類のレイアウト構造定義 |
| `02_カテゴリタグ語彙集.md` | スライド役割を示すタグ一覧 |
| `03_まとめバナー定型句.md` | 最下部結論文の定型 |
| `04_装飾3階層原則.md` | 構造装飾／意味装飾／雰囲気装飾の分離 |
| `05_セミナー全体構成フロー.md` | プレゼン1本の標準構成 |
| `06_台本パターンマッピング表.md` | 台本キーワード→推奨パターン |
| `07_出力フォーマット仕様.md` | ChatGPT貼り付け用プロンプトの形式 |
| `08_雰囲気モディファイア集.md` | 100種以上の雰囲気バリエーション |
| `09_データビジュアル詳細プロンプト集.md` | グラフ・表・マトリクス等の専用プロンプト |
| `10_実例抽出パターン集.md` | 実例から抽出した色味・雰囲気・スライドパターン |
| `11_自動生成モード.md` | ルートB（Codex自動生成）・ルートC（OpenAI API）の実行手順 |
| `12_トラブルシューティング集.md` | 症状別の復旧手順30項目超（不具合時は必ず参照） |
| `../scripts/generate_slides_api.py` | ルートC用のAPI一括生成スクリプト |
| `presets/` | デザインテーマ別プリセット（HEXカラー込み）50種 |

## プリセット一覧

| ファイル | テーマ | 用途 |
|---|---|---|
| `presets/01_pink_neon.md` | ピンク×ネオン | SNS派手系 |
| `presets/02_green_graffiti.md` | グリーン×グラフィティ | ストリート個性派 |
| `presets/03_blue_comic.md` | ブルー×コミック | アメコミ明るい |
| `presets/04_yellow_manga.md` | イエロー×マンガ | 漫画インパクト |
| `presets/05_purple_neon.md` | 紫×ネオン | 未来AIテック |
| `presets/06_orange_pop.md` | オレンジ×ポップ | 親しみ初心者 |
| `presets/07_red_business.md` | 赤×ビジネス | モダンビジネス |
| `presets/08_navy_geometric.md` | ネイビー×幾何 | プロフェッショナル |
| `presets/09_white_minimal.md` | 白×ミニマル | 洗練クリーン |
| `presets/10_black_premium.md` | 黒×プレミアム | 高級重厚 |
| `presets/11_watercolor_natural.md` | 水彩×ナチュラル | やさしい癒やし |
| `presets/12_beige_earth.md` | ベージュ×アースカラー | 落ち着き大人 |
| `presets/13_pastel_girly.md` | パステル×ガーリー | かわいい女の子 |
| `presets/14_japanese_sumi.md` | 和風×墨絵 | 伝統侘び寂び |
| `presets/15_dark_red_cyber.md` | 黒×赤サイバー | テックプレゼン |
| `presets/16_luxury_gold.md` | 白×黒×ゴールド豪華セミナー | AI講座・高級LPサムネ |
| `presets/17_colorful_pop.md` | カラフルPOPコミック講座 | SNSカルーセル・初心者講座 |
| `presets/18_blue_tech.md` | 青×白テック講座 | AI・IT系講座・実務説明 |
| `presets/19_elegant_sakura.md` | 上品ホワイト×桜ナチュラル講座 | 女性向けAI講座・植物/桜 |
| `presets/20_aurora_gradient.md` | オーロラグラデーション×モダン | スタートアップ・テック |
| `presets/21_dark_neon_tech.md` | ダークモード×ネオンアクセント | SaaS・エンジニア・AI講座 |
| `presets/22_bento_grid.md` | ベントーグリッド×ミニマル | プロダクト紹介・情報整理 |
| `presets/23_editorial_magazine.md` | エディトリアル×雑誌風 | ブランディング・思想系 |
| `presets/24_naive_hand_drawn.md` | 手書き×ナイーブアート | 親近感・エッセイ系 |
| `presets/25_soft_clay_3d.md` | 3Dソフトクレイ | アプリ紹介・かわいい系テック |
| `presets/26_glassmorphism.md` | グラスモーフィズム×フロスト | モダンUI・クール系ビジネス |
| `presets/27_y2k_chrome.md` | Y2Kレトロフューチャー×クローム | Z世代・トレンド系SNS |
| `presets/28_vaporwave_citypop.md` | ヴェイパーウェイブ×シティポップ | 音楽系・ノスタルジー |
| `presets/29_showa_retro.md` | 昭和レトロ×クリーム喫茶 | 食系・レトロ商品 |
| `presets/30_newspaper_mono.md` | 新聞×モノクロエディトリアル | ニュース解説・時事系 |
| `presets/31_chalkboard_edu.md` | 黒板×チョーク教育 | 授業風・教育系 |
| `presets/32_picturebook_kids.md` | 絵本×キッズパステル | 子育て・ファミリー向け |
| `presets/33_medical_clean.md` | 医療×クリーンミント | 医療・ヘルスケア |
| `presets/34_finance_navy_gold.md` | 金融ネイビー×ゴールド | 銀行・資産運用・お金系 |
| `presets/35_eco_green_natural.md` | エコグリーン×SDGsナチュラル | 環境・オーガニック |
| `presets/36_sunset_travel.md` | サンセットオレンジ×トラベル | 旅行・ライフスタイル |
| `presets/37_mono_photo_bold.md` | モノクロ写真×ボールドタイポ | ブランディング・ストーリー |
| `presets/38_popart_halftone.md` | ポップアート×ハーフトーン | アート系インパクト |
| `presets/39_scandinavian_hygge.md` | 北欧スカンジナビアン×ヒュッゲ | 暮らし・インテリア |
| `presets/40_terracotta_boho.md` | テラコッタ×ボヘミアン | 女性起業家・ウェルネス |
| `presets/41_emerald_luxury.md` | エメラルド×ホテルラグジュアリー | 高級サービス |
| `presets/42_bordeaux_elegant.md` | ワインボルドー×エレガント | 美容系高単価・グルメ |
| `presets/43_lavender_healing.md` | ラベンダー×ヒーリング | 癒やし・メンタルケア |
| `presets/44_coral_vitamin.md` | コーラル×ビタミンフレッシュ | 美容・フィットネス・朝活 |
| `presets/45_industrial_concrete.md` | インダストリアル×コンクリート | 無骨・ストイック自己啓発 |
| `presets/46_isometric_flat.md` | アイソメトリック×フラットイラスト | 仕組み解説・IT資料 |
| `presets/47_journal_notebook.md` | 手書きノート×ジャーナル | 勉強・手帳術系 |
| `presets/48_galaxy_space.md` | 宇宙×ギャラクシー | 夢・ビジョン・壮大系 |
| `presets/49_japan_blue_modern.md` | 和モダン×藍色ジャパンブルー | 伝統×現代・地方創生 |
| `presets/50_maximalist_energy.md` | マキシマリズム×エナジーカオス | イベント告知・若者向け |

## 設計原則

1. **構造とデザインは完全分離**：50パターン（不変）× デザインテーマ（自由）
2. **ChatGPT前提の出力**：最終アウトプットはChatGPTの画像生成機能（最新の画像生成モデル）に貼れるテキスト
3. **色番号は必ずHEXで明示**：ClaudeとChatGPTの色解釈の差を防ぐ
4. **プリセット追加で拡張**：新デザインテーマはプリセット1ファイル追加で対応
