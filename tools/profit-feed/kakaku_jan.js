// 価格.com の JAN検索で最安値（送料・ポイント別）を取る。1ページごとに5秒空ける。
// 使い方: window.__targets に [{jan,...}] を入れてから browser_run_code_unsafe(filename=このファイル)
async (page) => {
  const targets = await page.evaluate(() => window.__targets || []);
  const p = await page.context().newPage();
  const out = [];
  for (const t of targets) {
    try {
      const r = await p.goto('https://kakaku.com/search_results/' + t.jan + '/', {waitUntil:'domcontentloaded', timeout:60000});
      await p.waitForTimeout(2500);
      const txt = await p.evaluate(() => document.body.innerText);
      if ((r && r.status() >= 400 && r.status() !== 404) || /captcha|ロボット|アクセスが制限|Access Denied/i.test(txt)) { out.push({...t, blocked:true}); break; }
      const prices = [...txt.matchAll(/¥([\d,]{3,})\n\n([^\n]+)\n\nショップへ行く/g)].map(m => ({price:+m[1].replace(/,/g,''), shop:m[2]}));
      prices.sort((a,b) => a.price - b.price);
      out.push({...t, n:prices.length, min:prices[0]||null, shops:prices.slice(0,3)});
    } catch (e) { out.push({...t, err:String(e).slice(0,80)}); }
    await p.waitForTimeout(5000);
  }
  await p.close();
  await page.evaluate(v => window.__out = v, JSON.stringify(out));
  return out.length;
}
