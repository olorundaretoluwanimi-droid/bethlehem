// node tools/check.mjs [step] → every `step` s (default 0.5): text boxes from window.TEXTS(t); reports overlapping pairs and boxes off the frame
import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url';
const LIB = process.env.LIB || 'C:/Users/HP/lemo-opuscar';
const { openDemo, closeServer } = await import(pathToFileURL(path.join(LIB, 'core/render/page.mjs')).href);
const DEMO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const { browser, page } = await openDemo(DEMO, { w: 1080, h: 1920 });
const errs = []; page.on('pageerror', e => errs.push('PAGEERROR ' + e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
await page.waitForFunction(() => window.READY, null, { timeout: 120000 });
const step = +(process.argv[2] || .5), dur = await page.evaluate(() => window.DUR); const seen = new Set();
for (let t = 0; t < dur; t += step) {
  const r = await page.evaluate(t => window.TEXTS(t), t);
  for (const b of r) if (b.x0 < 20 || b.x1 > 1060 || b.y0 < 10 || b.y1 > 1900) { const k = 'off' + b.id + b.text; if (!seen.has(k)) { seen.add(k); console.log(`${t.toFixed(1)} OFF ${b.id} "${b.text}" [${b.x0|0},${b.y0|0},${b.x1|0},${b.y1|0}]`); } }
  for (let i = 0; i < r.length; i++) for (let j = i + 1; j < r.length; j++) { const a = r[i], b = r[j];
    if (a.x0 < b.x1 - 2 && b.x0 < a.x1 - 2 && a.y0 < b.y1 - 2 && b.y0 < a.y1 - 2) { const k = a.id + a.text + '|' + b.id + b.text; if (!seen.has(k)) { seen.add(k); console.log(`${t.toFixed(1)} OVERLAP ${a.id} "${a.text}" × ${b.id} "${b.text}"`); } } }
}
console.log('errors:', errs.slice(0, 10).join('\n') || 'none'); await browser.close(); closeServer(); process.exit(0);
