# Panasonic ポータブルカセット（RQ-S / RQ-SX 系）ジャンク修理の実現性

調査日時: 2026-12-04 10:16 JST ／ 方法: Web検索・WebFetch・yt-dlp（字幕と概要欄のみ）。ログイン・購入・問い合わせはしていません。
対象機種: RQ-S30 / S50 / S70 / S75 / S90F / SX3 / SX5 / SX52 / SX72 / SW20（SHOCK WAVE）/ CW02

> 取得できなかったもの: stereo2go フォーラムは毎回「Verify You Are Human」画面が出たため本文を読んでいません（captcha は解いていません）。petervis.com は 403、goo blog（京とんび）はサービス終了で DNS が引けないため、楽天ブログのミラーを読みました。webspareparts.com は 429 が返ったため、検索結果の抜粋だけ使っています。

---

## 結論（先に要点）

| 項目 | 判定 |
|---|---|
| 初心者が「確実に」直せるか | **△ 条件付き**。ベルト交換だけでも**基板のはんだを外す作業（8〜12か所程度）が必須**。はんだ吸い取りができれば 1台あたり約1時間（ベルトの溶け残りが多いと更に時間がかかる）。 |
| 一番多い故障 | ① ベルトが溶ける・伸びる ② **RQ-SX のクラッチ押さえ（黒いワッシャー状の樹脂部品）の割れ** ③ 電池端子の酸化 |
| メルカリの「ギア・爪交換済」 | 上の②（ギア押えバネ保持部品／clutch retaining disc）を交換した、という意味だと推定（**未確認**。出品者に聞いてはいません）。 |
| 部品は手に入るか | ベルト: 機種別キット ¥1,200〜1,800（webspareparts）、eBay で SX52/53 用2本 $9。クラッチ押さえ: 真鍮製 4.10€（fixyouraudio）、中国製の樹脂＋バネ付きもあり。**メーカー純正部品は供給終了**。 |
| 汎用ベルトで代用できるか | **非推奨**。純正は 0.5〜0.6mm 角でとても細い。汎用品で動いても**ワウフラッター（音の揺れ）が出た**という実例あり。フル整備品として売るなら機種別キットを使う。 |
| ベルト交換だけで直る割合 | **未確認**（数値データは見つからず）。逸話は下の「5」を参照。 |

---

## 1. 故障モード

| 故障 | 対象 | 症状 | 出典・原文 |
|---|---|---|---|
| ベルトが溶ける・伸びる | 全機種 | モーターは回るがテープが走らない | 京とんび RQ-SX15:「テープが走行しない（モーター音はする）」→ 原因「ゴムベルト（2種）の劣化」「ポリウレタン製…加水分解」 [1] |
| **クラッチ押さえ（ギア押えバネ保持部品）の割れ** | **RQ-SX 系（AR10 メカ）** | 巻き取り不良・再生できない・早送りしかできない | 京とんび:「中心部から外周部にまで、亀裂が生じている。」「接着剤や熱溶着による安定した修理が困難なため、交換以外に確実な修理方法がない。」[1] ／ YouTube RQ-SX15:「このバネを支えるこの留め…プラスチックのパーツなんですけどこれが割れるんだな…この機種の特徴で、こいつが割れることによって動かなくなるっていうケースがほとんど」[2] ／ 英語動画:「the clutch retainer… even though that one was in one piece it didn't stay in one piece for long so it's definitely worth replacing it」[3] |
| 中央ギアの割れ | RQ-SX 系 | 動かない | 英語動画:「that little one in the middle is one that's prone to failure… I've only had a couple fail」「it can crack along the face and then it would stop working」[3]。**ギア本体の割れはそれほど多くない**、という報告 |
| ピンチローラーの劣化 | 全機種 | 再生が不安定・溝ができる | 京とんび:「ピンチローラー＋アームの一体部品で交換。左右で部品が異なる」[1] ／ 英語動画:「check the pinch rollers haven't got a groove worn in them」「if it's gone hard… probably need to change」[3] |
| 電池端子の酸化 | 全機種（ガム電池） | 電源が入らない・動作が不安定 | fixyouraudio:「The contacts are oxidized/sulfided, in most cases they are the reason why the walkman does not work correctly.」[4] |
| 液漏れによる基板の腐食 | 一部 | 電源ランプが点かない | iFixit の Panasonic 機（RQ-SQ20 と表記、機種名は未確認）:「found it had battery leak corrosion around IC4」[5]。**基板まで腐食した個体は初心者には不向き** |
| モーター内の汚れ・ゴムかす | 全機種 | 回転が不安定・ワウ | 英語動画: ゴムかすが残ると「quite bad wow and flutter」、新しいベルトも傷む [3] |
| オートリバース機構 | — | — | **未確認**（典型故障としての記述は見つからず。RQ-SX15 動画ではリバースが正常に動作 [2]） |
| S-XBS 回路 | — | — | **未確認**（故障例は見つからず） |
| ネジ穴の割れ | RQ-SX | 締めすぎると樹脂のネジ山が割れる | stereo2go の検索抜粋より（本文は captcha のため未読） |

**メカの種類**: RQ-S 系と初期の SX は AR90 メカで**ベルト1本**。SX の大半は AR10 メカで**ベルト2本（大1・小1）＋クラッチ押さえ**（stereo2go の検索抜粋と [3]「these are slightly earlier models with a single belt all these other units in the middle have two belts」）。
fixyouraudio:「All Panasonic RQ-S walkmans use the same mechanics, they differ only in placement of components on the main PCB.」[4]

---

## 2. ベルトの仕様

| 機種群 | ベルト | 寸法 | 出典 |
|---|---|---|---|
| RQ-S 系（S30/S50/S70/S75/S90F など、1本ベルト） | 細い角ベルト 1本 | **内径 65mm、太さ 0.6mm**。「Thicker belt (0.7 or even 0.8 mm) will work, but you will be out of specs.」 | fixyouraudio [4] |
| RQ-SX 系（2本ベルト・AR10） | 純正 RDV0037 ＋ RDV0044（または RDV0038） | 「約0.5-0.6mm角と細いため、バンコード丸ベルト(φ1mmから)で代替できない」 | 京とんび RQ-SX15 [1] |
| RQ-SX52 / SX53 | 2本セット | 寸法の記載なし | eBay 出品（検索抜粋、$9.00） |
| RQ-SW20 / RQ-CW02 / RQ-SX3 / SX5 / SX72 | — | **未確認**（機種別の寸法は見つからず。SX72 は2本ベルト機という報告あり） | — |

**汎用の 0.5mm 角ベルトは使えるか**:
- 内径と太さが合えば**動くことは動く**（fixyouraudio は 0.7〜0.8mm でも動くと記載。ただし規格外）[4]
- 実例: 汎用ベルトで直した人の動画（機種名なし・Panasonic 機）では「市販のものを使用したので…ワウフラっていうんですかが発生しててね…聞くに耐えない感じ」[6]
- 京とんびの記事では、φ1mm の丸ベルトは太すぎて代用できないとしている [1]
- → **売り物にするなら機種別キット**（webspareparts / fixyouraudio / Mana Tree / DeckTech）。英語動画でも「buy a set from DeckTech or Mana Tree… AliExpress I've had some good success」[3]

---

## 3. 交換部品の入手性と価格

| 部品 | 入手先 | 価格 | 備考 |
|---|---|---|---|
| ベルトキット（機種別、0.6mm） | webspareparts.com（日本円表示あり） | ¥1,200（SX25・SX70F など）〜 ¥1,800（SX53 など） | 検索抜粋で在庫10と表示。**RQ-S70・RQ-SW20 の専用ページは検索で見つからず**（RQ-S60・RQ-SW6 はあり） |
| ベルト2本（SX52/SX53） | eBay | US$9.00 | 検索抜粋 |
| ベルト2本（RQ-SX 汎用） | Newegg（中国系） | 価格は未確認 | 「2pcs Thin Belt for Panasonic RQ-SX Series」 |
| ベルト＋バネ＋ピンチローラー等のセット | eBay（中国系） | 価格は未確認 | 「RQ-SX spring 1pc, RQ-SX belt 2pcs」を含む |
| **クラッチ押さえ（真鍮、CNC 削り出し）** | fixyouraudio.com | **4.10€**（SX15〜SX55 など16機種分を確認）、SX76 は $4.90 | 「Dimensions: same as original」。英語動画:「the brass ones are definitely better quality」、取り付けは「quite tricky」[3] |
| クラッチ押さえ＋ワッシャー | eBay | US$5.70 | 検索抜粋 |
| クラッチ押さえ（中国製の樹脂、バネ付き） | AliExpress | 価格は未確認 | 英語動画:「those come in plastic and they're actually okay」「I've not had any fail yet」[3] |
| 中央ギア（金属製の代替品） | fixyouraudio | 価格は未確認 | 英語動画:「if yours is broken you can buy a metal replacement」[3] |
| 3Dプリントのギア | — | **未確認** | 個人の複製例はある（YouTube「ギア複製成功…？」2018年、概要欄「噛み合わせが悪いため異音がする… 早送りが出来ない」[7]）。**市販品は見つからず** |
| ピンチローラー | 純正: 供給終了 [1] ／ fixyouraudio に「pinch rollers」のカテゴリあり | 価格は未確認 | 機種別の適合は未確認 |
| 純正部品（Panasonic） | — | — | 京とんび:「必要な交換部品の大半がメーカー供給終了となっているので、修理は非常に困難だ。」[1]（2015年時点） |

---

## 4. 難しさ・時間・道具

| 項目 | 内容 | 出典 |
|---|---|---|
| はんだ外し | **必須**。fixyouraudio: モーター端子4本以上、ソレノイド2本、電池マイナス1本、テープ検出スイッチの基板3〜4か所。日本の動画では「ハンダを吸い取る箇所は…10箇所」 | [4] [6] |
| こて温度 | 「Be careful not to use temperature higher than 300C, as otherwise you will destroy PCB.」（fixyouraudio）／ 英語動画は約320℃ | [4] [3] |
| はんだを外さない方法 | 「Panasonic RQ-SX model belt change without de-soldering board?」（SX52、20分）。概要欄に「with a bit of luck, patience and a lot of care」とあり、**運に左右される方法** | [8] |
| 1台あたりの時間 | 「if you get lucky and you don't have to remove too much bits of belt then it will only take you about an hour to refurbish one of these」— ゴムかすが多い個体はそれ以上 | [3] |
| ショートの危険 | RQ-S15 は側面基板に小さなはんだ点が約12か所あり、組み戻したあとショートした例（S25 は3か所）。**機種によって難しさが違う** | stereo2go 検索抜粋 |
| 部品をなくす危険 | クラッチ押さえとバネは分解中や再生テスト中に飛んで「invariably got lost」 | [3] |
| 必要な道具 | はんだごて（温度調整付き）、はんだ吸い取り器（ポンプ）または吸い取り線、精密ドライバー、精密ピンセット、IPA（無水エタノール等）、綿棒・つまようじ、軽い油（ファン用）、リチウムグリス、ギターピック（ケースやモーターを開ける用） | [3] [4] |
| 道具代 | 約 ¥5,000〜10,000 程度（**推定・未確認**。はんだごてステーション＋吸い取り器＋精密工具） | — |
| 速度調整 | 半固定抵抗で調整。正確にやるには基準テープが要る（[3] は動画内では扱っていない） | [3] |

**初心者向けの評価（まとめ）**:
- はんだ吸い取りを数台練習すれば、**ベルトとクラッチ押さえの交換は再現性がある**作業。英語動画の作者も「I've had quite good success in restoring these units」[3]
- ただし ①RQ-S15 のように基板が複雑な機種 ②液漏れで基板が腐食した個体 ③ピンチローラーが硬化した個体（純正は供給終了）は難しい
- 「フル整備済」として ¥8,500〜26,000 で売るには、**ワウフラッターが出ないこと**が条件。汎用ベルトでは聞くに耐えない音になった例がある [6]

---

## 5. ベルト交換だけで直る割合

**未確認**（統計データは見つかりませんでした）。手がかりになる逸話:

| 発言 | 意味 | 出典 |
|---|---|---|
| 「こいつ（ギア押え）が割れることによって動かなくなるっていうケースがほとんど…もちろんゴムの劣化もあるけど」 | SX 系はベルトに加えて**クラッチ押さえの交換もほぼ必要** | [2] |
| 「the gear… prone to failure… I've only had a couple fail」 | 中央ギアの割れは少ない | [3] |
| 「even though that one was in one piece it didn't stay in one piece for long」 | 割れていなく見えても**クラッチ押さえは予防のために交換するべき** | [3] |
| 京とんび RQ-SX15: ベルト・クラッチ押さえ・ピンチローラーの3つを交換 | 1台で複数の部品が必要になった例 | [1] |
| 英語フォーラム（検索抜粋）: ベルトとクラッチ押さえを交換してもワウが残った例（SX72 など） | 部品交換だけでは直らない例もある | stereo2go 検索抜粋 |

→ 仕入れ前提として **SX 系は「ベルト2本＋クラッチ押さえ（＋バネ）」を1セット（約 ¥2,000〜2,500＋送料）** と見込むのが安全です（**推定**）。RQ-S 系（1本ベルト機）はクラッチ押さえの割れの報告が見つからず、ベルトと端子の清掃だけで直る可能性は SX より高いと考えられます（**未確認**）。

---

## 出典

1. 京とんび「【機器修理】Panasonic RQ-SX15 携帯カセットプレーヤー」（2015-02-08）https://plaza.rakuten.co.jp/kyotonbi/diary/201502080000/ （goo 版 RQ-SX70F の記事 https://blog.goo.ne.jp/kyotonb/e/4e29100616e915fa8b56a4f93d1cea52 は goo blog 終了のため読めず。検索抜粋では SX70F でも同じ黒いワッシャー状の部品に亀裂）
2. YouTube【趣味の部屋】Panasonic RQ-SX15 分解 修理 https://www.youtube.com/watch?v=4ul9Dj7uYNE （自動字幕）
3. YouTube「How to restore a 30 year old Panasonic RQ-SX "Walkman"」（2024-12-20、RQ-SX55、43分）https://www.youtube.com/watch?v=sqUw7CDcqpU （自動字幕・概要欄）
4. fixyouraudio「Panasonic RQ-S series walkmans – complete step-by-step repair guide」https://fixyouraudio.com/panasonic-rq-s-series-walkmans-repair-guide/
5. iFixit「Battery leak require board level repair」https://ts.ifixit.com/Answers/View/714615/Battery+leak+require+board+level+repair （検索抜粋のみ）
6. YouTube「【ジャンク】パナソニック カセットテーププレーヤー 修理手順紹介動画」https://www.youtube.com/watch?v=3wlcwJXNwGo （自動字幕。本体は送料込み300円で落札）
7. YouTube「ギア複製成功…？」https://www.youtube.com/watch?v=ZbgquD_tIOc （概要欄）
8. YouTube「Panasonic RQ-SX model belt change without de-soldering board?」https://www.youtube.com/watch?v=-bMe2DwsqQs （概要欄）
9. fixyouraudio クラッチ押さえ（RQ-SX76、真鍮製、4.10€）https://fixyouraudio.com/?p=4532 ／ 一覧 https://fixyouraudio.com/product-category/spare-parts/gears-parts/page/26
10. webspareparts Panasonic RQ series（ベルトキット ¥1,200〜1,800、検索抜粋）https://webspareparts.com/en-jp/collections/panasonic-rq-series-parts?page=7
11. stereo2go「Panasonic RQ-S series belt replacement tutorial」https://stereo2go.com/forums/posts/60983/ ／「Panasonic RQ-SX experience?」https://stereo2go.com/forums/posts/88696/ （本文は captcha のため未読、検索抜粋のみ）
12. petervis RQ-SX75 Drive Belts / Clutch Retaining Disc https://petervis.com/walkmans/rq-sx75/drive-belts.html （403。検索抜粋: 純正のクラッチ押さえは製造終了、キャプスタンベルトの交換には基板のはんだ外しが必要）

参考動画（字幕は 429 エラーで取得できず。タイトルのみ）: RQ-S70 修理 https://www.youtube.com/watch?v=c2Ecay87wF8 ／ RQ-SW20 修理 その2 https://www.youtube.com/watch?v=bm8m0wZeV2U ／ RQ-SX67V(SX75V) ベルト交換 https://www.youtube.com/watch?v=Sp5OUyqhar8 （自動翻訳字幕の中に「中央のギアを押さえるブラケットもひび割れている」「ベルトの1本が溶けてしまっている」）
