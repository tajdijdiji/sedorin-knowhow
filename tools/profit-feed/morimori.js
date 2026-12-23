// 森森買取のカテゴリ一覧から 新品の通常買取価格 を取る（1ページごとに4秒空ける）
// 使い方: browser_run_code_unsafe(filename=このファイル) → browser_evaluate(()=>window.__out, filename=raw/morimori_YYYYMMDD.json)
async (page) => {
  const cats = {'PS5':'/category/0101','Switch':'/category/0104','トレカ':'/category/0112','カメラ':'/category/05','美容・家電':'/category/06'};
  const p = await page.context().newPage();
  const items = []; const log = [];
  for (const [cat, path] of Object.entries(cats)) {
    const seen = new Set();
    for (let pg = 1; pg <= 15; pg++) {
      const url = 'https://www.morimori-kaitori.jp' + path + (pg > 1 ? '?page=' + pg : '');
      let rows = [];
      try {
        const r = await p.goto(url, {waitUntil:'domcontentloaded', timeout:60000});
        await p.waitForTimeout(2500);
        const status = r ? r.status() : 0;
        const txt = await p.evaluate(() => document.body.innerText.slice(0, 3000));
        if (status === 404) { log.push([cat, pg, 'END']); break; }
        if (status >= 400 || /captcha|ロボットではない|アクセスが制限|Access Denied/i.test(txt)) { log.push([cat, pg, 'BLOCK', status]); await p.close(); await page.evaluate(v => window.__out = v, JSON.stringify({blocked:true, log, items})); return JSON.stringify({blocked:true, log}); }
        rows = await p.evaluate(() => [...document.querySelectorAll('.mm1551-prow')].map(e => {
          const a = e.querySelector('.mm1551-prow__name a'); const m = (e.querySelector('.mm1551-prow__meta')||{}).innerText||'';
          const j = (m.match(/JAN[:：]?\s*(\d{8,14})/)||[])[1]||'';
          return {name:(a?a.innerText:'').trim(), jan:j, cond:((e.querySelector('.rk')||{}).innerText||'').trim(), kaitori:+(e.getAttribute('data-cond-new-price')||0)};
        }));
      } catch (err) { log.push([cat, pg, 'ERR', String(err).slice(0,80)]); break; }
      const fresh = rows.filter(r => r.jan && !seen.has(r.jan + r.name));
      log.push([cat, pg, rows.length, fresh.length]);
      if (!fresh.length) break;
      fresh.forEach(r => { seen.add(r.jan + r.name); items.push({cat, ...r}); });
      await p.waitForTimeout(4000);
    }
  }
  await p.close();
  await page.evaluate(v => window.__out = v, JSON.stringify({blocked:false, cats, n:items.length, log, items}));
  return JSON.stringify({blocked:false, n:items.length, log});
}
