# C. 海外（英語圏）から見た電脳せどり 2025〜2026
調べた日: 2026-12-03 00:00〜00:25（せどりん号・担当C）
範囲: 英語のYouTube・ブログ・業界ニュース・調査レポート・公的発表。
読み方: 【データ】= 調査・公式発表・取引の数字。【主張】= 動画・ブログ・講座販売者の意見や体験談。【推測】= 私の考え。
できなかったこと: Reddit は今回の道具では読めませんでした（リダイレクトされて中身が取れない）。Jungle Scout 2025年版の「どの売り方の人が何%」の数字は、ダウンロード登録の奥にあり取れていません（登録はしていません）。
前回の調べ（中古→eBay）と重なる部分は、くり返さずにそちらを参照しています:
- ./research/chuko_ebay_2026/en_web/REPORT.md
- ./repos/chuko-ebay-export-research/README.md

---

## 0. 先に結論（短く）

1. **アメリカのOA（ネットで買ってAmazonで売る）は「まだできる。でも新人には入口がとても狭い」が実際の姿です。**
   - 2025年はじめに、Amazonがブランドの出品許可を急に厳しくしました（10個の請求書で通ったものが200〜400個に）。古参の売り手が「売上が前年比70%減」と話しています【主張】。
   - 新しくAmazon.comで出品を始めた人は2025年に16.5万人で、2015年以降で最少（前年より44%減）【データ】。
   - 新人のアカウントで出品できる商品は「2%くらい」「10個に1個未満」という声が複数あります【主張】。
2. **再現性が高いと言われている形は3つです。**
   ① 「自分がすでに出品できるブランド」だけを探す（小さい売り手の店をまねる）→ 売上200〜300件で許可が自動で下りやすくなる【主張】
   ② リストの定番品（リプレン）ではなく、**期間限定セール・値下がり**をKeepaで判断して買う【主張】
   ③ **大手小売店からだけ買い、注文確認書と領収書を全部残す**（真贋の苦情・審査に勝てるのはこれだけ）【主張】
3. **日本→海外は、アメリカ向けの条件が悪くなりました。** 日本からの品は今、関税が最低12.5%（2026年7月24日から）【データ】。$800以下の免税はもう無いです【データ】。さらに2026年6月18日から、アメリカの人がメルカリ日本の品を**直接**買えるアプリが始まり、「メルカリで買ってeBayで売るだけ」の中抜き利益は減る方向です【データ＋推測】。
4. **あなたの状況（Amazon日本で許可が少ない・資金20万円・古物商なし）にそのまま移せる形**は、①（許可済みブランドだけを探す）、②（ポイント・セールの山だけを狙う）、③（大手からだけ買い証拠を残す）です。アメリカの「店頭のハイド・クリアランス」「売上税の免除」「Walmartマーケット」は日本には移せません。

---

## 1. アメリカ・イギリスのOA 2025〜2026

### 1-1. 全体の数字【データ】

| 何 | 数字 | 出典 |
|---|---|---|
| Amazon.comで新しく出品を始めた売り手（2025年） | 16.5万人。2015年以降で最少。前年比 −44% | [Marketplace Pulse](https://marketplacepulse.com/articles/amazon-seller-registrations-hit-decade-low-in-2025) |
| その中のアメリカ人の割合 | 16.3%（2016年は70.8%） | 同上 |
| 世界の活動中の売り手 | 2021年 240万 → 2025年末 165万 | 同上 |
| Amazonの第三者の売り手が売った個数の割合 | 2026年第2四半期 61%。売り手向けサービス収入 $46.8B（+16%） | [Tato Sells OA 動画 2026-11-02](https://www.youtube.com/watch?v=0KJNdC0aqBE)（Amazon決算の引用。原典は未確認） |
| 小さい売り手の利益率（粗利） | 10%超が57%、15%超が44%（2024年版調査。今の売り手だけに聞いているので、やめた人は入っていません） | [Jungle Scout 2024 PDF p.27](https://www.junglescout.com/wp-content/uploads/2024/02/The-State-of-the-Amazon-Seller-2024-Jungle-Scout.pdf) |
| 1年以内に黒字になった割合 | 全体の58%。小さい売り手で半年以内は35% | 同上 p.31 |
| 始めるのに使ったお金 | 64%が$5,000未満、25%が$1,000未満 | 同上 p.31 |
| 2025年の調査で多かった悩み | 送料の上昇38%、仕入れ値の上昇34%、広告費32% | [Jungle Scout 2025](https://www.junglescout.com/resources/reports/amazon-seller-report-2025/) |
| 古い調査での「利益率25%超」の割合 | OA 20%、自社ブランド21%、手作り28%（2020年版。古い） | [Jungle Scout 2020 PDF](https://www.junglescout.com/wp-content/uploads/2020/02/State-of-the-Seller-Survey.pdf)（検索の抜粋。原文は未確認） |

注意: Jungle Scout の調査は「今も売っている人」に聞いたものです。やめた人の声は入らないので、実際の成功率はこれより低いと考えるのが自然です【推測】。

### 1-2. 卸（ホールセール）の実測データ【データ・道具会社の自社集計】
[Seller Assistant「State of Amazon Wholesale Q3 2026」](https://www.sellerassistant.app/research/state-of-wholesale/2026-q3.md)（782人の卸の売り手、1,350万行の仕入れ表、2025年7月〜2026年8月、アメリカ）
- 仕入れ表1,000行のうち、利益が出そうな候補は**約41行（4%）**。
- 全商品の真ん中の値は、仕入れ値で買うと**−4.3%（赤字）**。利益が出るのは43.8%だけ。
- 仕入れ値が10%安くなると候補は約29%増える。10%上がると約24%減る。
- **約3割の商品に「ブランドから苦情を出された履歴」**がある。
- 半分（49.3%）の出品は、1人の売り手がカートの80%以上を取っている。
→ 卸でも「100個見て4個」。仕入れ値の数%が勝負を決める、という形です。

### 1-3. 2025〜2026年に起きた変化（アメリカ）

| 変化 | 中身 | 出典 |
|---|---|---|
| ブランド許可が厳しくなった（2025年3月ごろ〜） | 10個の請求書で通ったのが100〜400個に。申請すらできない「完全制限」が出てきた。サプリ・美容が特に多い | 【主張】[DAVE動画 2026-01-06](https://www.youtube.com/watch?v=jACmGiU61vg)、[Cosmic Deal Heather 2025-11-25](https://www.youtube.com/watch?v=dpibmUA2oic) |
| 許可は「アカウントの健全さと売上件数」次第に | 売上200〜300件で多くが自動で開く、という話 | 【主張】[DAVE](https://www.youtube.com/watch?v=jACmGiU61vg) |
| 苦情・審査の証拠 | 大手（Walmart・Target等）の注文確認書＋配達証明＋本人の銀行明細なら通る。海外通販・Telegram業者・知人からの仕入れは通らず、最悪アカウント停止 | 【主張】[DAVE](https://www.youtube.com/watch?v=jACmGiU61vg) |
| 価格の警告（Fair Pricing） | 高く出すと出品が止まる。廃盤品を寝かせて高く売る形が難しくなった | 【主張】[Heather](https://www.youtube.com/watch?v=dpibmUA2oic) |
| 在庫の混ぜ合わせ（コミングル）終了 2026年3月31日 | 転売の人は**1個ずつAmazonのラベルを貼る**のが必須に | 【データ】[PPC Land](https://ppc.land/amazon-ends-fba-commingling-on-march-31-what-really-changes-for-sellers/)、[amzprep](https://amzprep.com/amazon-commingled-inventory/) |
| Amazonのラベル貼り代行の終了 2026年1月1日（アメリカ） | 自分で貼るか、外の業者 | 【データ】[amzprep](https://amzprep.com/amazon-commingled-inventory/)、[Supply Chain Dive](https://www.supplychaindive.com/news/amazon-fba-prep-item-labeling-services-end/756289/) |
| 2026年の手数料変更 | 在庫が少ない手数料が商品ごとに、長期在庫の追加料金が181日からに早まる、燃料追加料金3.5% | 【データ（二次）】[Amazon公式告知](https://sellingpartners.aboutamazon.com/update-to-u-s-referral-and-fulfillment-by-amazon-fees-for-2026)、[efulfillmentservice](https://www.efulfillmentservice.com/2026/04/amazon-2026-fba-fee-changes-what-sellers-need-to-know/) |
| 返品 | 2026年2月から高額品の返品前チェックが無くなった。12月18日から自社発送も返品ラベル無料が必須 | 【データ（二次）】[ordoro](https://blog.ordoro.com/2026/01/15/amazon-high-value-return-policy-2026/)、[PPC Land](https://ppc.land/amazon-forces-prepaid-return-labels-on-us-seller-orders-from-december-18/) |
| 紛失の補てん | 自動になったが、売値ではなく**仕入れ値**で払われ、低めになりがち | 【主張】[DAVE](https://www.youtube.com/watch?v=jACmGiU61vg) |

### 1-4. 再現性があると言われている型（強い順・私の評価）

| 型 | 中身 | 支持する声 | 反対・注意の声 | 評価 |
|---|---|---|---|---|
| **A. 許可済みブランドだけを探す（ブランド浸透）** | 自分と同じくらい小さい売り手の店を見て、自分が出品できるブランドを探す → Keepaでそのブランドを検索 → 売上件数を積む | 「生徒が手動の許可申請ゼロで月$100k近く」【主張・講座販売】[DAVE](https://www.youtube.com/watch?v=jACmGiU61vg) | 新人の出品可は「2%」「10個に1個未満」【主張】[DAVE](https://www.youtube.com/watch?v=jACmGiU61vg)、[Tato](https://www.youtube.com/watch?v=0KJNdC0aqBE) | ◎ 新人の最初の一歩として理にかなっている |
| **B. 期間限定セール・値下がり狙い（Keepaで判断）** | 誰でも見つけられる定番品は、すぐ人が群がって値崩れする。セール・タイムセール・限定クーポンの品を、30/90/180日のカート価格と出品者数の推移で判断 | 「90%がOAで年$3M」【主張・講座販売】[Luke Rice 2025-10-04](https://www.youtube.com/watch?v=edzAW6KVIIY) | 「簡単で高ROIの品は数年前よりずっと少ない」【主張】[SellerAmp 2026-02](https://selleramp.com/tips-and-tutorials/is-online-arbitrage-still-a-viable-starting-model/) | ○ 再現性はあるが、目と時間が要る |
| **C. 大手から買い、証拠を全部残す** | 注文確認書・配達証明・明細を1つのPDFに。仕入れ表に全件記録 | [DAVE](https://www.youtube.com/watch?v=jACmGiU61vg)、[Marvin（生徒の体験）](https://www.youtube.com/watch?v=yfITdvgdkz0)【主張】 | ― | ◎ 守りとして必須 |
| **D. 試し買い→売れたら増やす（リプレン化）** | 最初は少量。売れたら2倍、3倍 | [Marvin（生徒の体験）](https://www.youtube.com/watch?v=yfITdvgdkz0)【主張】 | 「リプレンは卸の話。OAの定番品は真似されてすぐ崩れる」【主張】[Luke Rice](https://www.youtube.com/watch?v=edzAW6KVIIY) | ○ 少量テストは誰にでも有効 |
| **E. 割引の重ね掛け（キャッシュバック・ギフト券・カードのポイント）** | 「今日は利益が出なくても、ポイントやギフト券を足せば出る」 | [Marvin（生徒の体験）](https://www.youtube.com/watch?v=yfITdvgdkz0)【主張】 | ギフト券の購入はキャッシュバック対象外が多い・決められたクーポン以外を使うとキャッシュバックが消える【データ（規約の紹介）】[NerdWallet](https://www.nerdwallet.com/credit-cards/learn/stack-credit-card-rewards-with-these-tools)、[Kudos](https://www.joinkudos.com/blog/how-to-stack-rakuten-with-cashback-the-ultimate-guide) | ○ アメリカは1〜10%程度の上乗せ。日本の方が大きい（3章） |
| **F. 有料リード（候補リスト）を買う** | 毎日候補が届く | 業者は「平均ROI85%・1個$14」と自社発表【主張】[プレスリリース](https://markets.financialcontent.com/observernewsonline/article/marketersmedia-2025-11-14-online-arbitrage-with-profit-focused-fba-lead-list-for-amazon-sellers-updated) | 「リストの品は大勢が同時に買うので崩れる」【主張】[Luke Rice](https://www.youtube.com/watch?v=edzAW6KVIIY)、[Heather](https://www.youtube.com/watch?v=dpibmUA2oic)（自分もリスト販売をしていたと明かした上で） | × 同じ品に人が集まるので再現性は低い |
| **G. 店頭のクリアランス（RA）** | 店舗の値下げ品 | 「初心者に一番おすすめ、$50〜200で始められる」【主張・講座販売】[Jashustles 2026-01](https://www.youtube.com/watch?v=XxcfwpFn6ew) | 「美容のRAは9割死んだ。売上70%減」【主張】[Heather](https://www.youtube.com/watch?v=dpibmUA2oic) | △ 日本には移しにくい |

### 1-5. 失敗のパターン（よく出てくるもの）
- 買ってから出品許可を確かめた → 売れない在庫になる【主張】[Tato](https://www.youtube.com/watch?v=0KJNdC0aqBE)、[Marvin（夏にサプリを買って溶ける品で出せなかった例）](https://www.youtube.com/watch?v=yfITdvgdkz0)
- 手数料を低く見積もった・需要を見ずに多く買った・1つの商品にお金を寄せすぎた【主張】[SellerAmp](https://selleramp.com/tips-and-tutorials/is-online-arbitrage-still-a-viable-starting-model/)
- 道具の「利益が出る（緑）」表示だけ見て、出品者数の増え方を見なかった → 値崩れ【主張】[Luke Rice](https://www.youtube.com/watch?v=edzAW6KVIIY)
- 出どころがあいまいな仕入れ（海外通販・SNSの業者）→ 審査で証明できず永久停止の例【主張】[DAVE](https://www.youtube.com/watch?v=jACmGiU61vg)
- 時給で考えると、週15時間以上だと時給$15〜18程度で、勤めた方がよいという試算【主張】[ecomcircles](https://ecomcircles.com/blog/tactical-arbitrage-review/)

### 1-6. 混み具合（飽和）について
- 新しく始める人は減っています（上の Marketplace Pulse）【データ】。ただし減った理由は関税・手数料・広告費で、OAだけの話ではありません。
- 一方「出品許可の壁があるので、古い情報で来た新人がやめていく。だから残った人には良い」という見方もあります【主張】[DAVE](https://www.youtube.com/watch?v=jACmGiU61vg)。
- まとめると、**「人は減ったが、新人が入れる場所はもっと減った」**です【推測】。

### 1-7. イギリス
- イギリスのOAについて、2026年の数字つきの独立した体験談は見つかりませんでした。出てくるのは道具会社のブログだけです（例: [ProfitPath](https://profitpath.com/en/blog/amazon-retail-arbitrage) は「£200未満で始める人が多い」と書くが結果の数字なし）【主張】。
- イギリスのFBA配送料は2025年12月に平均£0.26下がった、という記事があります【データ（二次）】[Simply Business](https://www.simplybusiness.co.uk/knowledge/retail/selling-on-amazon-uk-guide-for-small-business/)。

---

## 2. 日本が仕入れ先で、海外の人が買う形

### 2-1. 国境のルール（2026年12月時点）【データ】
| 項目 | 今 | 出典 |
|---|---|---|
| アメリカの$800以下免税 | 2025年8月29日に全ての国で停止 | [Japan Post](https://www.post.japanpost.jp/service/send/oversea/information/2025/0825_01_en.html)、[Fortune](https://fortune.com/asia/2025/08/26/japan-suspends-some-parcel-deliveries-us-trump-tariffs/) |
| 日本の品への関税 | 2025年8月〜15% → 2026年2月20日に最高裁がその根拠（IEEPA）を違法と判断 → 2月24日〜一時的に10% → **2026年7月24日から「通常の関税と合わせて12.5%」**（301条） | [Foreign Policy](https://foreignpolicy.com/2026/02/20/supreme-court-tariffs-trump-ruling-ieepa/)、[nippon.com](https://www.nippon.com/en/news/yjj2026072400366/)、[Dorsey](https://www.dorsey.com/newsresources/publications/client-alerts/2026/7/announced-section-301-tariffs)、[Federal Register](https://www.federalregister.gov/documents/2026/07/28/2026-15181/notice-of-actions-in-section-301-investigations-of-acts-policies-and-practices-of-various-economies) |
| 今後の不安 | 日本を対象にした別の301条の調査がまだ続いていて、さらに関税が足される可能性 | [Dorsey](https://www.dorsey.com/newsresources/publications/client-alerts/2026/7/announced-section-301-tariffs) |
| 日本郵便でアメリカへ | 2026年4月14日に再開。$100超〜$2,500以下は関税を前払い（アプリ）が条件 | [Japan Post](https://www.post.japanpost.jp/service/send/oversea/information/2026/0413_01_en.html)、[eCommerceBytes](https://www.ecommercebytes.com/2026/04/13/japan-post-lifts-suspension-of-us-bound-merchandise/) |
| eBay | アメリカ向けは関税込み（DDP）が必須 | [eBay Japan 2025年間レポート（記事）](https://ecnomikata.com/ecnews/cross-borderec/49835/) |
| EU | 2026年7月1日から、€150以下の品に**1品目€3**の関税（2028年7月まで）。11月1日から手数料も（€2と報じられるが公式の額は未確認） | [欧州委員会](https://commission.europa.eu/news-and-media/news/ensuring-fairness-and-safety-eur3-customs-duty-low-value-parcels-2026-06-29_en)、[Baker McKenzie](https://globalimportblog.bakermckenzie.com/?p=23280) |
| EUへの郵便 | ドイツ・フランスなど8か国が日本からのネット販売の小包を返送すると発表し、郵便は一部止まった（国ごとに違う） | 【主張（解説動画）】[Medusa Japan 2026-11-20](https://www.youtube.com/watch?v=Lk7PtPfvFCI)。日本郵便の国別表で要確認 |

計算の例（Medusa Japan の例）: $100のフィギュア → アメリカでは関税$12.50＋申告の手数料。EUは€3＋手数料で、€40より高い品ならEUの方が軽い【主張（解説動画）】[Medusa Japan](https://www.youtube.com/watch?v=Lk7PtPfvFCI)。

### 2-2. 売れている品（eBay日本の公式の数字）【データ】
- 女性服・ブランドバッグが1位。トレカの伸びが一番（2025年 1.74倍、シングルが約7割）。カメラが大きく伸びた。イギリス・オーストラリア向けが伸びた【データ】[eBay Japan 2025年間レポート（記事）](https://ecnomikata.com/ecnews/cross-borderec/49835/)、[eBay プレスリリース PDF](https://www.ebay.co.jp/image/preview/media/Pressrelease20260309.pdf)
- 日本のeBayセラーの73%が中古品を売っている。中古を出す日本のセラーは2023→2025で19%増【データ】[ecのミカタ](https://ecnomikata.com/ecnews/cross-borderec/51352/)、[eBay Inc.](https://www.ebayinc.com/stories/news/the-power-of-knowing-a-product-was-used-in-japan/)
- 2025年のアメリカ側の買い手は、関税が怖くて買うのをやめたり途中で取り消したりした【データ（eBayの説明）】同上
- くわしい品目別の話は前回の調べ（中古→eBay）にあります。

### 2-3. 海外の買い手・転売者からの見え方【主張】
- 「日本の中古ブランドバッグは本物が多く状態が良い。日本のeBayで買ってアメリカのeBayで売る。$300〜500の差が無いと買わない。$1,500で買ったLVを$4,000超で売り$2,200の利益」【主張・2025年4月＝関税前、講座への誘導あり】[Mike Prez](https://www.youtube.com/watch?v=G5PUBGYqkVY)
  → 海外の人は「**日本人セラーから買って自国で売る**」側でもあります。日本人セラーの競争相手は、日本人だけでなく、日本から仕入れる海外の転売者です【推測】。
- 代行業者（Buyee・ZenMarket）の手数料: Buyee は2026年4月に1注文¥300→¥500。ZenMarketは1品¥300〜800【主張（比較サイト）】[japanlanded](https://japanlanded.pages.dev/articles/buyee-vs-zenmarket/)

### 2-4. メルカリ日本のアメリカ向けアプリ（2026年6月18日〜）の影響
【データ】
- アメリカの人が、メルカリ日本・メルカリShopsの品を、AI翻訳・ドル払い・メルカリが検品と国際配送をする形で直接買える。代行業者を通さなくてよい【データ】[Digital Commerce 360](https://www.digitalcommerce360.com/2026/06/19/mercari-launches-us-app/)、[Value Added Resource](https://www.valueaddedresource.net/mercari-opens-global-app-to-us/)
- メルカリの本物確認サービスもアメリカの買い手に広げた。オークション形式も予定【データ】[Value Added Resource](https://www.valueaddedresource.net/mercari-expands-japan-authentication/)
- トレカは一部対象（未開封パック・箱は対象外、決められた鑑定会社以外の鑑定品も対象外）【データ（二次）】[japan.co.jp](https://japan.co.jp/e/reports/mercari-japan-us-app-collectibles-2026.html)
- 越境の取引額は2026年6月期で1,122億円（取引全体の約9%）【データ（二次）】[Quartr要約](https://quartr.com/events/mercari-4385-q4-2026_o0BQOrDg)。アメリカの人が新アプリでいくら買ったかは公表されていません。

【推測】
- 「メルカリで買ってeBayで売るだけ（価値を足さない）」の差益は、特にトレカ・アニメグッズで縮む方向です。アメリカの買い手が同じ品をメルカリの値段＋手数料で直接見られるようになったからです。
- 逆に、**日本のメルカリに出品すると、何もしなくてもアメリカ・台湾・香港の買い手にも見える**ようになりました。国内で仕入れて、国内のメルカリに出すだけで、海外の需要も取れる可能性があります（関税・配送はメルカリ側が処理）。どの品がどれだけ海外に売れているかは未確認なので、実際に出品して確かめる必要があります。

---

## 3. 日本に移すと、どうなるか

### 3-1. そのまま移せるもの
| アメリカの型 | 日本での形 | 違い・注意 |
|---|---|---|
| A. 許可済みブランドだけを探す | Amazon.co.jp で、小さい売り手の店（出品者のページ）を見て、自分が出品できるブランドを探し、Keepa（amazon.co.jp対応）でブランド検索 | 日本でも新人は制限が多い（あなたのアカウントで実際に経験済み）。「売上200〜300件で自動で開く」がAmazon日本でも同じかは不明。自分のアカウントで、月ごとに出品可能な割合を数えて確かめるのが確実【推測】 |
| B. セール・値下がり狙い＋Keepa | 楽天スーパーSALE・お買い物マラソン、Yahoo!ショッピングの日替わり、家電量販店のポイント、Amazonのタイムセール（刈り取り） | 日本はポイントの上乗せがアメリカより大きいことが多い（アメリカのキャッシュバックは1〜10%程度）。ただし**みんな同じ日に同じ品を買う**ので、ポイント山の翌週に値崩れしやすい。2026年ブラックフライデーの実測では、Amazonで買って買取店に売る形は138品中0品が黒字でした（社内の記録）【データ・社内】 |
| C. 大手から買い証拠を残す | 楽天・Yahoo!の公式店、家電量販店の公式通販など、身元が確かな店から買う。注文確認・配送記録・カード明細を1つにまとめて保管 | Amazon日本の審査で何が通るかは公式に書かれていない。アメリカでは「大手の注文確認書が通る」が実感として語られている【主張】 |
| D. 少量テスト→増やす | そのまま使える | ― |
| E. 割引の重ね掛け | ポイント・クーポン・ギフト券（PayPay・楽天キャッシュ等） | ポイントは「現金」ではなく、使う先が限られる。利益計算では「ポイントを何に使って何円になるか」まで決めておく【推測】 |

### 3-2. 移せない・違うもの
| アメリカの事情 | 日本では |
|---|---|
| 売上税の免除証明（仕入れで売上税を払わない） | 無い。日本は消費税。インボイス登録・仕入税額控除の扱いで差が出る。**輸出なら消費税が戻る（輸出免税）**のは日本→海外の強み |
| 古物の許可が要らない | 日本は古物営業法。「使うために取引された物」は新品でも古物にあたる（法2条）。お店（会社）から新品を買う電脳せどりは不要とする解説が多いが、メルカリ等の個人から買う形は必要になりやすい。警察署で確認が確実 [e-Gov 古物営業法](https://laws.e-gov.go.jp/law/324AC1000000108)、[解説（士業）](https://www.shigyo.co.jp/search_post/logistics/kobutsu/%e5%8f%a4%e7%89%a9%e3%81%a8%e3%81%af/) |
| 店頭の隠れ値下げ（Walmart・Target・TJ Maxx） | 日本はこの文化が小さい。そもそもOAの話ではない |
| Walmartなど別の大きな販売先 | 日本は楽天・Yahoo!に出す手もあるが、出店料が高い。メルカリ・ヤフオクが現実的 |
| 在庫の混ぜ合わせ終了（アメリカ 2026年3月31日） | Amazon日本で同じ変更があるかは確認できていません（日本語の解説記事は米国の話を紹介しているだけ）[freee](https://www.freee.co.jp/kb/kb-inventory-management/mixed-inventory/)、[beancount](https://beancount.io/ja/blog/2026/07/28/amazon-ending-stickerless-commingled-inventory-fba-sellers-guide)。セラーセントラルのお知らせで要確認 |

---

## 4. 独立した証拠と、講座の主張の見分け

| 種類 | 例 | 信用度 |
|---|---|---|
| 独立した集計 | Marketplace Pulse（新規の売り手数）、連邦官報・日本郵便・欧州委員会（ルール）、eBay・メルカリの公式発表 | 高い |
| 道具会社の自社データ | Seller Assistant（卸の候補は4%）、Jungle Scout（今の売り手だけに聞く調査） | 中。母集団にかたよりあり |
| 講座を売る人の動画 | DAVE（生徒が月$100k）、Luke Rice（年$3M）、Jashustles（$50万）、Marvin（生徒の体験談） | 低い。**全員がコーチング・講座・道具の紹介リンクつき** |
| 講座を売っていない（か、明かしている）人 | Cosmic Deal Heather（売上70%減、自分のリスト販売にも触れる）、Tato（「10個に1個未満しか出品できない、1つの例」） | 中〜高。数は少ない |
| リード業者 | 「平均ROI85%」 | 低い。発表ごとに数字が変わる |

見えた傾向: 「OAは死んでいない」と言う人はほぼ全員が講座・コーチングを売っています。「死んだ」と言う人は、自分の売上の落ち方を数字で出しています。両方に共通する点は「**許可・証拠・データ分析の3つができない新人はまず勝てない**」です【推測】。

---

## 5. あなたの状況に当てはめると（私の評価）

前提: 18歳・東京・資金約20万円・Amazon日本は新規で制限が多い・eBay可・古物商まだ・購入は1件ずつ許可が必要。

| 順 | 型 | 当てはまり | 理由 |
|---|---|---|---|
| 1 | 許可済みブランドだけを探す（A）＋少量テスト（D） | ◎ | お金をかけずに始められる。まず「自分が出せる品」の一覧を作るだけで、買わなくてよい。売上件数が増えると許可も増える（アメリカの話、日本は要確認） |
| 2 | ポイント・セールの山だけ狙う（B・E） | ○ | 進行中のFBAポイントせどり計測（2週間・お金を使わない）とそのまま一致。計測で「1日10品以上・各¥1,000以上」が出るかが判断材料 |
| 3 | 証拠を残す（C） | ◎（守り） | 最初の1個から。仕入れ表・注文確認・配送記録をまとめる |
| 4 | 日本→eBay（中古・価値を足す） | ○ | アメリカは12.5%関税＋DDPで薄くなった。イギリス・オーストラリア・EU（€3）を混ぜる。古物商が先（前回の調べのとおり） |
| 5 | メルカリ日本に出す（海外の人にも見える） | ？（試す価値あり） | 輸出の手間をメルカリが持つ。どれだけ海外に売れるかは未確認 |
| × | 有料リスト・店頭RA・ブランド許可を請求書で買う | × | 同じ品に人が集まる／日本に無い／アメリカでも通らなくなった |

---

## 出典の動画（字幕で確認したもの）
| 動画 | 公開 | 種類 |
|---|---|---|
| [DAVE「Amazon Just Changed Online Arbitrage Forever」](https://www.youtube.com/watch?v=jACmGiU61vg) | 2026-01-06 | 講座あり |
| [Cosmic Deal Heather「Retail Arbitrage Is Dead」](https://www.youtube.com/watch?v=dpibmUA2oic) | 2025-11-25 | 有料グループ（自分で明かす） |
| [Luke Rice「Is Online Arbitrage Dead in 2026?」](https://www.youtube.com/watch?v=edzAW6KVIIY) | 2025-10-04 | コーチングあり |
| [Tato Sells OA「Is Amazon FBA Still Worth It in 2026?」](https://www.youtube.com/watch?v=0KJNdC0aqBE) | 2026-11-02 | 誘導なし（短い） |
| [Jashustles「RA vs OA vs Wholesale」](https://www.youtube.com/watch?v=XxcfwpFn6ew) | 2026-01-30 | 講座・道具の紹介あり |
| [Marvin「I Tried Amazon OA For 6 Months」（生徒インタビュー）](https://www.youtube.com/watch?v=yfITdvgdkz0) | 2025-01-14 | コーチングあり |
| [Medusa Japan「The $800 Door Closed」](https://www.youtube.com/watch?v=Lk7PtPfvFCI) | 2026-11-20 | 企業向け支援会社 |
| [Mike Prez「Flipping Luxury Bags From Japanese eBay」](https://www.youtube.com/watch?v=G5PUBGYqkVY) | 2025-04-18 | 誘導あり・関税前 |
