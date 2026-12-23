# 抽出ルール（1動画 = jsonl 1行）
入力: ./research/denno_20261203/a_raw/tx/<ID>.txt
 1行目 = メタ情報JSON（title, channel, upload_date, desc=概要欄冒頭）。2行目以降 = [mm:ss] 字幕（自動字幕なので誤変換あり。数字は文脈で慎重に読む）。
出力: 指定された jsonl に1動画1行で追記（UTF-8, ensure_ascii=False）。キー:
- id, url ("https://www.youtube.com/watch?v=<ID>"), title, channel, upload_date
- scheme: 手法を短く（例「Keepa×楽天ポイント→Amazon FBA」「ヤフオク中古→メルカリ」）
- scheme_tags: 次から複数可 ["keepa_price_gap","point_rakuten","point_yahoo","kaden","yoyaku","chuko_net","mercari_to_amazon","amazon_to_mercari","kaitori","china_oem","book_media","karitori","outlet_sale","failure","general"]
- speaker_role: "seller_of_course"(スクール/コンサル/LINE誘導で教材を売る人) / "student_of_course"(その受講生) / "independent"(教材販売なし) / "unknown"
- pitch: {"line":bool,"school_or_consult":bool,"tool_sale":bool,"note":"概要欄やセリフの根拠"}
- claims: [{"type":"利益"|"売上"|"不明", "amount":"月利60万 等", "period":"", "who":"本人/受講生/出演者", "ts":"mm:ss"}]  ※利益と売上(月商)を必ず分ける。言い方があいまいなら "不明"
- capital: 開始資金・仕入れ額の発言（ts付き）。なければ ""
- time_to_result: 結果までの期間（ts付き）
- requirements: {"kobutsu": "要/不要/言及なし", "listing_gate": "出品規制・許可の話", "credit_card": "カード枠の話", "other": ""}
- items: 具体的な商品例の配列 [{"name":"商品名（型番まで分かれば）","buy_price":数値or null,"buy_where":"","sell_price":数値or null,"sell_where":"","profit":数値or null,"date_context":"いつの話か","ts":"mm:ss","shown_on_screen_only":bool}] 字幕から読み取れる範囲で。名前が出ず数字だけなら name="(名前不明)"
- failures: 失敗・赤字・やめた話・リスク（ts付きの短文配列）
- competition_speed_tools: 速さ・ツール・競合依存の話（例「通知ツールで即買い」「出品者が増えて値崩れ」）短文配列
- data_vs_claim_note: 画面やデータで示された（【データ】）のか、口頭の主張（【主張】）だけか、1〜2文
- reproducibility_note: 18歳・資金20万・新規アカウント（出品規制多い）・古物商なし の人が真似できるか、1〜2文
- quality: 1〜5（具体性。5=商品名・仕入値・売値・日付まで出る）
推測で埋めない。分からなければ null / ""。
