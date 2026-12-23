# eBay「無在庫」は本当にできる？ 調べた結果（2026年11月版）

作成: 2026-11-14 00:50ごろ（JST）／作成: AI
きっかけ: X の「eBay × AI × 無在庫 × ほぼ自動で月利50万円」という投稿

前に書いた報告（ここでは繰り返しません。数字の細かい表はそちら）:
- ./research/mizaiko_scheme_20261102.md （無在庫のやり方）
- ./research/ebay_100k_plan_20261103.md （月10万円の計画）
- ./research/ebay_shipping_and_gaps_20261103.md （発送と関税）

読み方:
- 「（未確認）」＝公式の裏付けが取れていない情報です。
- 「（宣伝あり）」＝書いた人が講座・ツールを売っています。数字は割り引いて読んでください。
- 為替は **1ドル＝155円** で計算しています（仮。今日の相場は見ていません）。

---

## 0. 先に結論（5行）

1. **eBayの「無在庫」は、やり方しだいで規約の文面上はOK。** ただし「他の店（Amazon等）からお客様へ直接送る」は **禁止**。自分（または発送代行）で受け取り、詰め替えて、自分の名前で送るなら文面上は違反になりません。
2. **本当の危険は「在庫切れキャンセル」と「アカウント停止」。** キャンセルは1件ごとに減点（ディフェクト）。新規アカウントは停止されると **「仕入れの明細（在庫証明）」** を求められます。無在庫だとこれが出せません。
3. **米国向けは2025年10月から「関税をセラーが前払い（DDP）」が必須。** 日本の物は関税 **約12.5%**（2026年7月24日から）。その分、利益が薄くなりました。EU向けも2026年10月1日からDDPが必須です。
4. **新しいアカウントは最初「月10品・500ドル」くらいしか出品できません。** 1か月目に月50万円は、計算上ほぼ不可能です。正直な目安は **1か月目 0〜2万円、3か月目 数万〜10万円（うまくいった場合）**。
5. **「AI×無在庫で月50万・ほぼ自動」は、消費者庁が注意している売り文句とそっくりです**（「月50万が当たり前」）。お金を払う講座・モニター募集には入らないことをおすすめします。やるなら **自分で、少しだけ在庫を持つ形** から始めます。

---

## 1. eBayのルール：無在庫はOK？

### 1-1. 公式の文

| 内容 | 公式の文（要約） |
|---|---|
| OK | 卸の会社（ホールセラー）から、お客様へ直接送ってもらうのはOK |
| **ダメ** | **eBayに出品して、他の小売店やマーケットプレイス（Amazon・メルカリ等）で買い、そこから直接お客様へ送る** |
| 責任 | どんな送り方でも、**出品ページに書いた日数の中で届ける責任** はセラーにある |

出典: https://www.ebay.com/help/selling/posting-items/setting-postage-options/drop-shipping?id=4176 （日本語表示）

→ **「売れてから買い、自分で受け取って、自分で送る」は、この文の中では禁止されていません。** 日本の無在庫セラーはみんなこの形です。
→ ただし、Amazonの箱・納品書のまま転送すると「直送」と同じに見えます。**必ず詰め替える** 必要があります。

### 1-2. 守らないと下がる数字

| 項目 | ルール | 出典 |
|---|---|---|
| 在庫切れキャンセル | **1件ごとにディフェクト（減点）**。理由を「Buyer asked cancellation」とウソで選ぶのは規約違反。くり返すと出品削除・販売制限 | https://wwwcojp.ebay.com/knowledge/policy/article108 |
| 減点の上限 | 取引の減点率 **2%まで**（それを超えると「Below Standard」）。Top Rated は0.5%（第三者のまとめ・2026年11月） | https://slayva.com/ebay-top-rated-seller-requirements/ （未確認・公式でない） |
| Below Standard が続くと | 4か月以上続くと手数料が上がる（豪州サイトの案内・2026年8月から） | https://www.ebay.com.au/help/selling/selling-seller-performance/seller-performance-standards?id=4347 |
| 発送日数（ハンドリングタイム） | 支払いから運送会社に渡すまでの日数。**書いた日数を守る**。選べるのは当日〜30営業日 | https://wwwcojp.ebay.com/knowledge/policysetting/article34 |
| 遅れの扱い | 日数内に追跡番号の受付スキャンがあれば「遅れ」にしない保護あり | 同上 |

**無在庫セラーの守り方（日本でふつうにやられていること）:**
- 発送日数を **3〜10日** に長めに設定する（例: トレカは10日がよいという解説・宣伝あり）。出典: https://japanebayschool.com/archives/20816
- 仕入れ先で品切れ・値上がりしたら、**すぐ eBay の数量を0にする**（在庫の見張り）。
- 仕入れ先は **何個も在庫がある新品**（Amazonの在庫が多い物、型番がはっきりした物）を選ぶ。**メルカリ・ヤフオクの1点物は、売れた時にはもう無いことが多く、無在庫には向きません。**

### 1-3. 新しい日本セラーが止められる典型パターン

- 登録直後や、急に出品・売上が増えた時に **「アカウント停止」メール** が来る。
- 解除に要る書類は3つ（eBay Japan公式）:
  1. 顔写真つき身分証（マイナンバーカードは表だけ。番号は出さない）
  2. 住所の証明（3か月以内の公共料金・銀行・カードの明細）
  3. **在庫の証明＝最近出品した商品を買った明細**（仕入れ先・商品名・数・単価・支払いが見えるもの。「明細の無い領収書は無効」）
- 出典: https://wwwcojp.ebay.com/knowledge/account03/article212
- **無在庫だと 3 が出せません。** これが無在庫の一番大きな弱点です。対策は「最初の出品は実際に買って手元（または倉庫）にある物にする」ことです。

### 1-4. 2026年に増えたルール

- **eBay利用規約（2026年2月20日から）:** 「ロボット・スクレイパー・データ収集ツール・**AIエージェント（LLMのボット）** など自動の手段で eBay を使うのは、eBay の事前の許可がない限り禁止」と書き足されました。
  出典: https://www.valueaddedresource.net/ebay-bans-ai-agents-updates-arbitration-user-agreement-feb-2026/ ／ https://www.ecommercebytes.com/2026/01/21/ebay-bans-ai-shopping-agents-updates-arbitration-provision/
  → eBay公式の出品ツール（API・CSV一括出品）は使えますが、**「AIがブラウザでeBayを勝手に動かす」形は危険** です。

---

## 2. 始めるのに必要なもの（日本に住む個人・2026年）

| 項目 | 内容 | 出典 |
|---|---|---|
| 年齢 | **18歳以上ならOK**（オーナーは若年なので登録できます） | https://wwwcojp.ebay.com/knowledge/account03/article201 |
| アカウントの種類 | 個人事業主なので **ビジネスアカウント** がよい（開業届は10/8提出済み） | 前回報告 ebay_100k_plan_20261103.md |
| 本人確認 | 身分証・住所の書類。登録住所はほかの登録とそろえる | 上の 1-3 |
| 最初の出品上限 | **月10品・合計500ドルくらい**（人によって違う）。毎月はじめに見直し。条件がそろうと「Request higher selling limits」ボタンが出る | https://wwwcojp.ebay.com/knowledge/listing1/article39 ／ 数字は https://stockcrew.co.jp/insights/article_general_ebay_guide_2026-05-27 （未確認・宣伝あり） |
| 上限を上げる近道 | eBay Japanの **「販売サポート」**（無料・日本語）。開業届の控え＋身分証＋住所書類で申し込み。通ると 250品・25,000ドル等に上がった例 | 前回報告 1-2（未確認） |
| 売上の受け取り | eBay → **Payoneer** → 日本の銀行。Payoneerで円に替える時に最大2%ほど引かれる | https://www.payoneer.com/ja/ebay-payout/ ／ https://wwwcojp.ebay.com/start |
| 入金の保留 | 新しいセラーは代金が **最大21〜30日** 止まることがある | https://export.ebay.com/en/fees-and-payments/payments/payment-holds/ |
| 古物商の許可 | **中古品（メルカリ・ヤフオクの物など）を仕入れて売るなら必要**。[登録地の県警]（[登録地]の警察署）に申請。手数料19,000円・約40日 | 前回報告（未確認） |

**Payoneer について:** 前回の記録では「10/20 にPayoneer承認ずみ」とあり、Shopee側のつなぎ込みが止まっている状態です。**同じPayoneerでeBayもShopeeも受け取れます**。eBayとつなぐ時に電話番号のSMS確認が要る可能性があるので、あなたがいる時にやります（未確認）。

---

## 3. お金：手数料・送料・関税

### 3-1. eBayの手数料（日本のセラー）

| 項目 | 金額 | 出典 |
|---|---|---|
| 出品手数料 | 月250品まで無料。それ以上は1品0.35ドル（ストア無し） | https://wwwcojp.ebay.com/start/business/business-fee |
| 落札手数料 | 多くのカテゴリーで **13.25〜15%**（トレカ 13.25%、カメラ・フィギュア等 約13.6%）。**送料・関税も含めた合計にかかる** | 同上 ／ https://japanebayschool.com/archives/24307 （宣伝あり） |
| 1注文ごと | 0.40ドル（10ドル以下は0.30ドル） | 同上 |
| 海外決済手数料 | **1.35%**（日本の住所のセラー。売上が増えると下がる） | https://export.ebay.com/en/fees-and-payments/seller-fees/international-fees/ |
| 両替 | Payoneerで最大約2% | 前回報告 |
| **合計の目安** | **売値の約16〜17%** | |
| ストア（任意） | Starter 4.95ドル/月〜。最初は不要 | https://wwwcojp.ebay.com/start/business/business-fee |

### 3-2. 米国の関税（とても大事）

| いつ | 何が起きたか | 出典 |
|---|---|---|
| 2025/8/29 | 米国の「800ドル以下は関税なし（デミニミス）」が **全部の国で停止** | https://export.ebay.com/en/resources/important-updates/us-tariffs |
| 2025/8/27 | 日本郵便が米国あての販売品の引き受けを停止 | https://www.post.japanpost.jp/service/send/oversea/information/2026/0413_01.html |
| **2025/10/17** | **eBay：日本→米国、2,500ドル未満は DDP（関税をセラーが前払い）必須。** 全部の運送会社が対象。DDU（お客様払い）で送って関税トラブルになると、セラーの減点・悪い評価は消せない。続けると販売制限 | https://wwwcojp.ebay.com/ddp-info |
| 2026/4/14 | 日本郵便が一部の局で再開（関税の前払いアプリが必要） | https://www.lnews.jp/2026/04/s0413702.html |
| **2026/7/24** | **日本の物の関税は「ふつうの関税＋追加」で合計12.5%**（ふつうが12.5%以上なら追加なし。古い収集品・美術品など一部は対象外） | https://wwwcojp2.ebay.com/tariffs |
| 2026/10/1 | eBay：日本→EU、150ユーロ以下も DDP 必須 | https://export.ebay.com/en/fees-regulations-policies/ebay-policies/shipping-policy-japan-korea-eu/ |
| **2026/10/15** | 日本郵便、米国あてを **ほぼ全部の郵便局で再開**。ただし2,500ドル以下の物は **Zonos か SafePackage のアプリで事前登録＋関税前払い** が必要。トレカは「印刷物」でなく「小形包装物・EMS（物品）」で送る | https://www.post.japanpost.jp/service/send/oversea/information/2026/1023_01.html |

**つまり:** 米国に売る時は、**関税約12.5%＋手続き料** を最初から値段に入れておく必要があります。前は「関税はお客様持ち」でよかったので、ここが X の古い成功談との大きな違いです。

### 3-3. 送り方と送料の目安（米国あて）

| 送り方 | 0.5kg | 1kg | 日数 | メモ | 出典 |
|---|---|---|---|---|---|
| **SpeedPAK Economy**（eBay公式・Orange Connex） | 約1,943円 | 約2,848円 | 8〜12営業日 | 一番安い。DDP対応。燃料代等は別。関税の手続き料：関税の2.1%＋1件225〜245円 | https://satoshi100.blog/海外発送記事/speedpak-economy-ryoukinhyou/ （2026年7月更新・個人ブログ）／ https://japanebayschool.com/archives/20816 |
| SpeedPAK（FedEx/DHL経由） | 上より高い | | 2〜5日 | DDP対応。DHLは関税前払い手数料2%（最低850円） | https://japanebayschool.com/archives/20816 |
| eLogi（FedEx等の割引） | 約2,000〜2,700円（300〜500g封筒） | 未確認 | 2〜5日 | 入金が早く戻る | 前回報告（未確認） |
| FedEx 定価（参考） | 封筒0.5kg 11,210円 | | | 定価。割引サービスを通すとずっと安い | https://www.fedex.com/content/dam/fedex/international/rates/fedex-rates-if-ja-jp-2026.pdf |
| 日本郵便 EMS（米国＝第4地帯） | 3,900円 | 5,300円 | 速い | ＋Zonos等で事前登録・関税前払い | https://www.post.japanpost.jp/send/oversea/charge/list-ems/all.html |
| CPaSS | ― | ― | ― | eBay公式の発送管理画面（無料）。SpeedPAKのラベルを作る所 | https://wwwcojp.ebay.com/cpass-the-new-ebay-shipping-platform |

### 3-4. 1個売るといくら残る？（例）

条件: 新品を Amazon で 5,500円で仕入れ、80ドル（12,400円）で売る、0.5kg、SpeedPAK Economy、発送代行料 400円（仮）。

| | 米国あて（DDP） | 英国・豪州あて |
|---|---|---|
| 売上 | 12,400円 | 12,400円 |
| eBay手数料（約15%＋0.4ドル） | −1,920円 | −1,920円 |
| 両替（2%） | −250円 | −250円 |
| 関税12.5%＋手続き料 | −約1,650円 | 0円（国による） |
| 送料 | −約2,000円 | −約1,500〜2,000円 |
| 発送代行（仮） | −400円 | −400円 |
| 仕入れ | −5,500円 | −5,500円 |
| **残り** | **約700円** | **約2,300〜2,800円** |

→ **米国あては、関税の分を値段に上乗せしないとほぼ残りません。** 上乗せすると売れにくくなります。
→ 「月50万円」を1個2,000円の利益で作るには **月250個** 売る必要があります。無在庫の1品が1か月に売れる確率は低い（数%・未確認）ので、**出品が数千品** 要ります。最初の上限は月10品です。

---

## 4. 何を売る？

### 4-1. 日本から売れている物（eBay Japan の発表）

| 物 | 内容 | 出典 |
|---|---|---|
| トレカ | ポケモンが一番。ONE PIECEカードは前年の約5倍（2026年4〜6月）。鑑定済みカードも約2倍 | https://www.commercepick.com/archives/101718 |
| 鑑定済みの漫画 | ONE PIECE・NARUTO・ドラゴンボールの初版など | 同上 |
| 時計 | セイコー1位、オメガ、カシオ | 同上 |
| カメラ・レンズ | 中古カメラ・レンズが伸びている | https://ecnomikata.com/ecnews/cross-borderec/49835/ |
| 米国以外への販売 | 関税の変更後、英国・豪州・欧州・アジアへの販売が増えた | 同上 |

### 4-2. 初心者向けの考え方

- **無在庫に向く:** 新品で、型番がはっきりしていて、Amazon・ヨドバシ等に在庫がたくさんある物（日本限定の模型・釣具・文房具・キャラクター雑貨など）。
- **無在庫に向かない:** トレカ（値段が毎日動く・1点物）、中古カメラ（1点物・状態の確認が要る）、メルカリ・ヤフオクの物（1点物）。→ これらは **先に買って在庫にする** 物です。
- 前回の結論（今も同じ）: 「日本限定の新品の大人向け趣味用品を、1個100〜300ドルで、少しだけ在庫を持って売る」が一番まとも。

### 4-3. 避ける物

| 物 | 理由 | 出典 |
|---|---|---|
| ブランド品・キャラクター品の一部 | 権利者の申し立て（VeRO）で出品削除。くり返すと出品停止3・7・10・30日、さらに販売停止 | https://wwwcojp.ebay.com/knowledge/policy/article13 |
| 偽物・コピー品 | 日本の法律で **輸出そのものが禁止**（関税法）。処罰の対象 | https://wwwcojp.ebay.com/start/business/prohibited |
| 電池入りの物（リチウム電池） | 航空便で送れない・送り方が限られる（未確認・運送会社ごとに確認） | ― |
| 食品・化粧品・医薬品 | 国ごとの規制が強い。初心者は避ける（未確認） | ― |
| 鉄・アルミ製品 | 米国で50%の追加関税（2025年8月時点の解説） | https://japanebayschool.com/archives/20816 |
| 他人の写真 | Amazon等の商品写真を勝手に使うと権利侵害になりうる。自分で撮るか、eBayのカタログ写真を使う（未確認） | ― |

---

## 5. 本当にいくら稼げる？ ツールは？

### 5-1. 売る側でない人の話

- 信頼できる「初心者の平均」の数字は **見つかりませんでした**。
- 個人の体験談（自己申告）: 「3か月で約10万円の収益」「4か月で月5万円」。出典: https://library.libecity.com/articles/01JZSXMQEY297VHQZ2CZT5ETS4 ／ https://library.libecity.com/articles/01JP1Z2A7JSAY0WD39RRDZA7XQ
- 挫折の理由として「手数料が複雑で、売れても利益が残っていなかった」がよく挙がる。2025年からは関税でさらに複雑。
- **AIの正直な見立て（あなたの条件）:**
  - 1か月目: **0〜2万円**（出品上限・入金保留のため）
  - 2か月目: 2〜5万円
  - 3か月目: 5〜10万円（うまくいって、上限が上がった場合）
  - 月50万円は、資金20万円・新規アカウントでは **1年以内でも難しい** と考えます。資金が回らない（入金まで3〜5週間）ためです。

### 5-2. ツール

| 種類 | 例 | 注意 | 出典 |
|---|---|---|---|
| 売れた値段を調べる | **Terapeak（セラーハブの中・無料）** | 正規。まずはこれだけで十分 | eBayセラーハブ内 |
| 出品・管理 | 3Dsellers（16ドル/月〜）など | eBay公式APIを使う物ならOK | https://revenuegeeks.com/ja/ebay/seller-tools |
| 無在庫の在庫見張り | AutoDS、ココナラの自作ツール等 | **仕入れ先（Amazon・メルカリ等）の画面を機械で大量に読むと、仕入れ先の規約違反・ロボット判定のおそれ**。Shopee・BigGoで実際にロボット判定を受けた（10/24・10/26）。Amazon は Keepa など正規の手段で見る | https://revenuegeeks.com/ja/ebay/dropshipping-tools ／ Amazon利用規約 https://www.amazon.co.jp/gp/help/customer/display.html?nodeId=201909000 （「データマイニング・ロボット等」の禁止。今日はページが開けず原文未確認） |

---

## 6. 「モニター募集／AI×無在庫で月50万」の危ないサイン

**消費者庁の注意喚起（2025年6月26日）:** SNSの副業広告 → 高いサポートプランを契約 → 稼げない、という相談が多数。勧誘の言葉に **「初心者でも簡単に稼げる」「月50万が当たり前になる」「儲けが出なければ返金保証」**。
出典: https://www.caa.go.jp/notice/entry/042732/

当てはまったら疑うサイン:

1. **「月○○万円」「ほぼ自動」「スマホだけ」** と金額と楽さを言い切る
2. **「モニター募集」「無料」→ LINEに登録 → 個別面談（Zoom）→ 数十万円の講座・ツール** という流れ
3. 「返金保証あり」（条件がとても厳しいことが多い）
4. 「今日だけ」「残り3枠」と **急がせる**
5. 実績が **スクリーンショットだけ**（eBayの売上画面は利益ではない。関税・手数料・仕入れが引かれていない）
6. 「無在庫はeBay公認」「アカウント停止されない」と言う（公式は在庫証明を求めることがある）
7. **リミットアップ代行・アカウント販売・評価の買い方** をすすめる（規約違反）
8. 仕入れ先を **機械で大量に読むツール** を売る（仕入れ先の規約違反のおそれ）
9. 「関税・DDP」の話が出てこない（2025年10月より前の古いやり方）
10. 特定商取引法の表記（会社名・住所・電話）が無い

**18歳の注意:** 2022年4月から18歳で成人です。**「未成年だから契約を取り消す」ことはできません。** 若い人がねらわれやすいので、契約・クレジット払い・借金での支払いは絶対にしないでください。困ったら **消費者ホットライン 188**。

---

## 7. Shopee台湾との重なり（使い回せる物）

| 項目 | Shopee台湾（今） | eBayで使える？ |
|---|---|---|
| Payoneer | 承認ずみ（記録）・Shopeeとはまだつながっていない | **◎ 同じ口座で受け取れる** |
| 発送代行 ラクロジ | Shopee用に契約手続き中 | **△ eBayの海外発送をしてくれるかは未確認**（公式サイトにeBayの記載なし・11/3確認）。聞くならあなたのOKを取ってから |
| Amazonでの仕入れ（方法A：あなたのアカウントで私が注文、最初の数件は毎回確認） | 決定ずみ | ◎ 同じ流れが使える |
| 商品リサーチ（ジブリ等のパズル） | 39〜76品を下書き | △ パズルは重い（1kg前後）。送料が高く米国では利益が出にくい。英国・豪州なら可能性あり（未確認） |
| 利益計算の仕組み（rieki_tw.py 等） | ある | ◯ 手数料・関税・送料の式を変えれば使える |
| ロボット判定の教訓 | Shopee・BigGoで判定を受けた | ◎ eBayでも同じ。**ゆっくり・正規のツールだけ** |
| 開業届・インボイス | 済み | ◎ ビジネスアカウント・販売サポートに使える |
| 消費税の還付 | ― | 輸出は消費税の還付の可能性あり（申告のやり方による。税理士・税務署に確認） |

**一番の違い:** Shopee台湾は「日本国内の倉庫に送れば、あとはShopeeが運ぶ」。eBayは **自分で国際発送して、米国は関税まで払う**。手間とリスクはeBayのほうが大きいです。

---

## 8. あなた向け：はじめの2週間の手順（お金をかけない順）

**方針:** 「AIで全自動の無在庫」ではなく、**「少しだけ在庫を持つ＋売れたら追加」** から始めます。無在庫は、アカウントが育ってから一部だけにします。

| 日 | やること | 誰が | お金 |
|---|---|---|---|
| 1日目 | この報告を読んで「やる／やらない」を決める。X の講座・モニターには申し込まない | あなた | 0円 |
| 1〜2日目 | **発送をだれがするか決める**（あなたは自分で送れない → ラクロジにeBay対応を質問するか、eBay向けの発送代行を探す）。質問の送信はあなたのOK後 | AI＋あなた | 0円 |
| 3日目 | eBay ビジネスアカウント作成（個人事業主）。SMS・身分証が要るのであなたと一緒に。Payoneer とつなぐ | 一緒に | 0円 |
| 3日目 | 2段階認証を入れる。パスワードは非公開
| 4〜5日目 | eBay Japan「販売サポート」に申し込む（開業届の控え・身分証・住所の書類） | 一緒に | 0円 |
| 4〜7日目 | **Terapeak（無料）で「日本から売れた物」を30品しらべる**。関税・送料込みで利益を計算。米国あて・米国以外あての両方 | AI | 0円 |
| 6〜8日目 | 出品ルールを設定（発送日数3〜5日、SpeedPAK Economy、米国は DDP、返品条件） | AI | 0円 |
| 8〜10日目 | **最初の5〜10品は「実際に買って在庫にする」**（家にある未使用品でも可。自分の物を売るのは古物商不要）。こうすると停止された時に在庫証明が出せる | あなたOK後にAIが注文 | 3〜5万円 |
| 10〜14日目 | 写真は自分で撮る（倉庫に頼む or あなた）。出品は初回だけあなたが確認 | 一緒に | 0円 |
| 並行 | 中古品（カメラ等）をやるなら **古物商の申請**（[登録地]の警察署） | あなた | 19,000円 |

**2週間で使うお金の合計:** 0〜約7万円（在庫3〜5万円＋古物商1.9万円をやる場合）。eBayは売れるまで手数料ほぼ0円。ツールの月額は **最初は0円** にします。

**1か月たったら見ること（やめる基準）:**
- 売れた数・1個の本当の利益（関税・手数料・送料・両替を全部引いた後）
- 減点（ディフェクト）が0か
- 1個あたり利益が1,500円未満なら、売る物か売る国を変える

---

## 9. まだ分かっていないこと

- ラクロジ（または別の代行）がeBayの国際発送・詰め替えをしてくれるか、料金
- 新しいアカウントの本当の出品上限（作ってみないと分からない）
- 販売サポートで今いくつまで上がるか
- Zonos・SpeedPAKの関税手続き料の今の金額
- Amazon.co.jp・メルカリの利用規約の原文（今日は開けませんでした）
- 今日の為替

---

## 出典一覧（主なもの）

- eBay ドロップシッピングの方針: https://www.ebay.com/help/selling/posting-items/setting-postage-options/drop-shipping?id=4176
- eBay Japan 在庫切れキャンセル: https://wwwcojp.ebay.com/knowledge/policy/article108
- eBay Japan アカウント停止の解除: https://wwwcojp.ebay.com/knowledge/account03/article212
- eBay Japan 18歳以上: https://wwwcojp.ebay.com/knowledge/account03/article201
- eBay Japan 出品上限: https://wwwcojp.ebay.com/knowledge/listing1/article39
- eBay Japan 手数料: https://wwwcojp.ebay.com/start/business/business-fee
- eBay 海外決済手数料: https://export.ebay.com/en/fees-and-payments/seller-fees/international-fees/
- eBay Japan DDP必須: https://wwwcojp.ebay.com/ddp-info
- eBay Japan 米国関税（2026/7/24の12.5%）: https://wwwcojp2.ebay.com/tariffs
- eBay 米国関税の経過: https://export.ebay.com/en/resources/important-updates/us-tariffs
- eBay EU向けDDP: https://export.ebay.com/en/fees-regulations-policies/ebay-policies/shipping-policy-japan-korea-eu/
- eBay 利用規約の改定（AIボット）: https://www.valueaddedresource.net/ebay-bans-ai-agents-updates-arbitration-user-agreement-feb-2026/
- 日本郵便 米国あて（2026/10/23）: https://www.post.japanpost.jp/service/send/oversea/information/2026/1023_01.html
- 日本郵便 EMS料金: https://www.post.japanpost.jp/send/oversea/charge/list-ems/all.html
- Zonos と日本郵便: https://zonos.com/ja/docs/postal/shipping-via-posts/zonos-and-japan-post
- SpeedPAK Economy 料金（個人ブログ）: https://satoshi100.blog/海外発送記事/speedpak-economy-ryoukinhyou/
- DDP の手数料の内訳（宣伝あり）: https://japanebayschool.com/archives/20816
- eBay Japan 2026年4〜6月の売れ筋: https://www.commercepick.com/archives/101718
- eBay Japan 2025年の年間レポート: https://ecnomikata.com/ecnews/cross-borderec/49835/
- Payoneer × eBay: https://www.payoneer.com/ja/ebay-payout/
- 消費者庁の注意喚起（2025/6/26）: https://www.caa.go.jp/notice/entry/042732/
- ツール比較: https://revenuegeeks.com/ja/ebay/dropshipping-tools
