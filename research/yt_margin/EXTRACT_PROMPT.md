You are extracting reselling/trading know-how from YouTube transcripts.
Use ONLY Read/Bash/Write (no browser, no web). Read each file listed in your group file, one at a time.
For EACH video, append ONE JSON line to the output file (create it if missing) with these keys:
- id (from the filename), title, channel, lang
- scheme: short name of the buy→sell method (e.g. "ヤフオクジャンクカメラ→eBay")
- category: product genre
- buy_from / sell_to: concrete sites/places
- used_goods: true/false (needs 古物商 in Japan if buying used for resale)
- country: where the seller operates (JP / US / UK / other)
- margin_claim: profit margin or concrete buy/sell/profit examples, quoted with numbers (e.g. "¥3,000で買って$99で売れた")
- profit_examples: list of concrete item examples with buy price, sell price, profit if stated
- speed_claim: how fast first sale / first profit / monthly profit came, with numbers
- capital: starting money mentioned
- key_tactics: 3-7 concrete, actionable tips (sourcing rules, what to look for, pricing, tools)
- risks: list
- works_from_japan: "yes" / "partly" / "no" + 5-word reason (e.g. US-only platform)
- hype: true if mostly ad for a school/LINE/course or claims revenue without profit
- evidence_quality: 1-3 (3 = shows real sales screens/numbers, 1 = talk only)
Write Japanese for text fields. Keep each line under 1,500 chars. Skip videos that are not about buying/selling goods (write {"id":..,"skip":true}).
Do not stop until every file in the group is done. At the end reply with: count processed, and the 5 strongest high-margin + fast schemes you saw (one line each with id).
