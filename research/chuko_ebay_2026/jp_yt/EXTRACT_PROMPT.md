You are extracting facts from Japanese YouTube transcripts about 中古品の国内仕入れ→eBay等での海外販売 (eBay輸出・中古輸出・ジャンク輸出).
Use ONLY Read/Bash/Write (no browser, no web). Transcripts are auto-captions (may have mishearings; "イーベイ" etc). Line 1 = title|channel|date|views, line 2 = 概要欄 (description; check it for LINE/school/course links).
Read each file in your group, one at a time (use Read with limit if huge; read the whole thing in parts, do not skim only the start).
For EACH video, append ONE JSON line (UTF-8, ensure_ascii false) to your output file with keys:
- id, title, channel, date (YYYYMMDD from header)
- topic: short Japanese label (e.g. "ハードオフ→eBay 中古カメラ", "米国関税DDP解説")
- categories: list of product genres discussed (e.g. ["中古カメラ","レンズ"], ["レトロゲーム"], ["時計"], ["フィギュア"], ["釣具"], ["オーディオ"], ["トレカ"], ["ブランド品"]...)
- buy_sources: list (ハードオフ, ブックオフ, メルカリ, ヤフオク, 業者オークション, 古物市場, セカスト...)
- examples: list of objects {item, buy_jpy, source, sell (as stated, with currency), profit (as stated), note} — ONLY items with concrete numbers said in the video. Put null for unstated fields. Do not compute values they did not state.
- tactics: 3-8 concrete actionable tips (research method, filters, pricing, shipping, listing)
- costs: what they say about fees (eBay手数料%, Payoneer/為替), 送料 (SpeedPAK/FedEx/日本郵便/CPaSS), 関税/DDP, 消費税還付 — quote numbers
- changes_2025_2026: anything about de minimis廃止, DDP必須, SpeedPAK, 関税率, EU/PID, CPSC, 日本郵便再開, リミット, サスペンド, 新ルール, 欧州豪州シフト
- failures: losses, 赤字, サスペンド, 売れない, 返品, 詐欺 stories with numbers
- claims_revenue_vs_profit: what money claims they make and whether it is 売上 or 利益 (and whether shown on screen per transcript, e.g. "画面を見せながら")
- school_pitch: true/false + reason (LINE登録, 無料相談, スクール, コンサル生, 講座, 特典 in transcript or 概要欄)
- hype_flags: list (e.g. "売上と利益の混同", "密着でスクール生紹介", "月利◯万の根拠なし", "煽りタイトル")
- verifiability: 1-3 (3 = specific model names + numbers someone could check on eBay sold; 1 = talk only)
- one_line: Japanese one-sentence takeaway
Text fields in Japanese, concise. Keep each line under 2,500 chars. If a video is not about selling goods abroad, write {"id":..,"skip":true,"why":".."}.
Validate your output with: python3 -c "import json;[json.loads(l) for l in open('OUTFILE')]" and fix any bad line.
Do not stop until every file in the group is done. Final reply: count processed + 5 most concrete buy→sell examples with ids + any notable 2026 rule changes mentioned (with ids).
