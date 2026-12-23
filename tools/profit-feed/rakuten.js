// 楽天JAN検索・安い順（1件ごと約6.5秒）。結果は window.__out → raw/rakuten_YYYYMMDD.json
async (page) => {
  const batch = ["4948872016940", "4948872415934", "4948872850391", "4948872016957", "4948872415910", "4948872850995", "4948872416542", "4948872017190", "4948872017152", "4948872017176", "4902370552683", "4948872017206", "4948872017169", "4549292185546", "4549292257274", "4960759917157", "4960759905901", "4549292204872", "4960759901514", "4955478182818", "4960759904058", "4960759901088", "4957792181706", "4549292138436", "4960759917003", "4549292119282", "4548736171282", "4548736173323", "4549995687187", "4549995687156", "4549995687170", "4549995687149", "4549995687163", "4549995192100", "4548736162600", "4548736162709", "4548736162655", "4548736175235", "4549995192131"];
  const p = await page.context().newPage();
  const out = [];
  for (const jan of batch) {
    try {
      await p.goto('https://search.rakuten.co.jp/search/mall/'+jan+'/?s=2',{waitUntil:'domcontentloaded',timeout:60000});
      await p.waitForTimeout(3500);
      const tx = await p.evaluate(()=>document.body.innerText.slice(0,2000));
      if (/captcha|ロボット|アクセスが集中|Access Denied/i.test(tx)) { out.push([jan,[],-2]); break; }
      const rows = await p.evaluate(()=>[...document.querySelectorAll('.searchresultitem')].slice(0,15).map(e=>{const a=e.querySelector('a[href*="item.rakuten"]');const t=(e.querySelector('h2')||a||{}).innerText||'';const pr=((e.querySelector('[class*="price--"]')||{}).innerText||'').replace(/[^\d]/g,'');return [t.replace(/\s+/g,' ').slice(0,60),+pr||0,a?a.href.split('?')[0]:'']}));
      const ok = rows.filter(r=>r[1]>0 && !/中古|訳あり|ジャンク|展示|開封|レンタル|ケース|カバー|フィルム|保護|互換|保証|加入料|修理/.test(r[0]));
      out.push([jan, ok.slice(0,2), rows.length]);
    } catch(e) { out.push([jan,[],-1]); }
    await p.waitForTimeout(3000);
  }
  await p.close();
  await page.evaluate(v => window.__out = v, JSON.stringify(out));
  return JSON.stringify({n: out.length, blocked: out.some(o=>o[2]===-2), empty: out.filter(o=>!o[1].length).length});
}