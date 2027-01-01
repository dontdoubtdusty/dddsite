// Checkup bench for dddsite: loads every page in headless Edge from a local server and reports, per page,
// load time (median and worst of the runs), bytes and requests, console errors, failed requests, frame times
// while idle, JS heap, and images stored much bigger than they are drawn.
// Run: node claude/bench.mjs [--runs 3] [--out file.json]
// Needs Microsoft Edge at its usual path. Uses no packages: Node's built-in http server and WebSocket.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const args = process.argv.slice(2);
const RUNS = Number(args[args.indexOf('--runs') + 1]) || 3;
const OUT = args.includes('--out') ? args[args.indexOf('--out') + 1] : null;
const EDGE = 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
const IDLE_MS = 3000;
const sleep = ms => new Promise(r => setTimeout(r, ms));

// Every page in the repo root plus the subfolder pages and one FHR episode as a sample of the 193.
function pageList() {
  const top = fs.readdirSync(ROOT).filter(f => f.endsWith('.html')).sort();
  const sub = ['birbcube/index.html', 'games/dotburg/wiki/index.html', 'cards/game.html', 'town/town.html'];
  const ep = fs.readdirSync(path.join(ROOT, 'fhr')).filter(f => f.endsWith('.html')).sort()[0];
  return [...top, ...sub, 'fhr/' + ep].filter(p => fs.existsSync(path.join(ROOT, p)));
}

// Plain static file server over the repo, like GitHub Pages without the CDN.
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css',
  '.json': 'application/json', '.txt': 'text/plain', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg',
  '.webp': 'image/webp', '.svg': 'image/svg+xml', '.mp3': 'audio/mpeg', '.ogg': 'audio/ogg', '.wav': 'audio/wav',
  '.ico': 'image/x-icon', '.gif': 'image/gif' };
function startServer() {
  const server = http.createServer((req, res) => {
    const rel = decodeURIComponent(new URL(req.url, 'http://x').pathname).replace(/^\/+/, '') || 'index.html';
    const file = path.join(ROOT, rel.endsWith('/') ? rel + 'index.html' : rel);
    if (!file.startsWith(ROOT) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404); res.end(); return; }
    res.writeHead(200, { 'Content-Type': TYPES[path.extname(file).toLowerCase()] || 'application/octet-stream' });
    fs.createReadStream(file).pipe(res);
  });
  return new Promise(r => server.listen(0, '127.0.0.1', () => r(server)));
}

// Minimal Chrome DevTools Protocol client over one WebSocket.
class Cdp {
  constructor(url) { this.ws = new WebSocket(url); this.id = 0; this.wait = new Map(); this.handlers = []; }
  open() {
    return new Promise((res, rej) => {
      this.ws.onopen = res; this.ws.onerror = rej;
      this.ws.onmessage = e => {
        const m = JSON.parse(e.data);
        if (m.id && this.wait.has(m.id)) { const w = this.wait.get(m.id); this.wait.delete(m.id); m.error ? w.rej(new Error(m.error.message)) : w.res(m.result); }
        else for (const h of this.handlers) h(m);
      };
    });
  }
  send(method, params = {}, sessionId) {
    const id = ++this.id;
    this.ws.send(JSON.stringify({ id, method, params, sessionId }));
    return new Promise((res, rej) => this.wait.set(id, { res, rej }));
  }
}

// Starts headless Edge with a throwaway profile and returns its browser WebSocket URL.
async function startEdge() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'dddbench-'));
  const proc = spawn(EDGE, ['--headless=new', '--disable-features=msWindowTabManagerPublic', '--remote-debugging-port=0', '--user-data-dir=' + dir,
    '--no-first-run', '--autoplay-policy=no-user-gesture-required', '--mute-audio', 'about:blank'], { stdio: 'ignore' });
  // Deletes the throwaway browser profile however the script ends; retries because Edge holds its files for a moment after it closes
  process.on('exit', () => { proc.kill(); for (let i = 0; i < 40 && fs.existsSync(dir); i++) { try { fs.rmSync(dir, { recursive: true, force: true }); } catch { Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, 250); } } });
  const portFile = path.join(dir, 'DevToolsActivePort');
  for (let i = 0; i < 100 && !fs.existsSync(portFile); i++) await sleep(100);
  const [port, wsPath] = fs.readFileSync(portFile, 'utf8').trim().split('\n');
  return { proc, dir, ws: `ws://127.0.0.1:${port}${wsPath}` };
}

// Loads one page once in a fresh tab with cache off and measures it.
async function measure(cdp, base, page) {
  const { targetId } = await cdp.send('Target.createTarget', { url: 'about:blank' });
  const { sessionId } = await cdp.send('Target.attachToTarget', { targetId, flatten: true });
  const r = { errors: [], warnings: [], failed: [], bytes: 0, requests: 0, external: 0, loadMs: null };
  const reqUrl = new Map();
  let loaded = false;
  const h = m => {
    if (m.sessionId !== sessionId) return;
    const p = m.params;
    if (m.method === 'Runtime.exceptionThrown') r.errors.push('exception: ' + (p.exceptionDetails.exception?.description || p.exceptionDetails.text).split('\n')[0]);
    if (m.method === 'Runtime.consoleAPICalled' && (p.type === 'error' || p.type === 'warning'))
      (p.type === 'error' ? r.errors : r.warnings).push(p.args.map(a => a.value ?? a.description ?? '').join(' ').slice(0, 200));
    if (m.method === 'Log.entryAdded' && p.entry.level === 'error' && !p.entry.url?.startsWith(base)) r.errors.push('log: ' + p.entry.text.slice(0, 200));
    if (m.method === 'Network.requestWillBeSent') { r.requests++; reqUrl.set(p.requestId, p.request.url); if (!p.request.url.startsWith(base) && !p.request.url.startsWith('data:')) r.external++; }
    if (m.method === 'Network.responseReceived' && p.response.status >= 400) r.failed.push(p.response.status + ' ' + p.response.url.replace(base, ''));
    if (m.method === 'Network.loadingFailed' && !p.canceled) r.failed.push(p.errorText + ' ' + (reqUrl.get(p.requestId) || '').replace(base, ''));
    if (m.method === 'Network.loadingFinished') r.bytes += p.encodedDataLength;
    if (m.method === 'Page.loadEventFired') loaded = true;
  };
  cdp.handlers.push(h);
  for (const d of ['Page', 'Runtime', 'Network', 'Log', 'Performance']) await cdp.send(d + '.enable', {}, sessionId);
  await cdp.send('Network.setCacheDisabled', { cacheDisabled: true }, sessionId);
  await cdp.send('Emulation.setDeviceMetricsOverride', { width: 1366, height: 768, deviceScaleFactor: 1, mobile: false }, sessionId);
  const t0 = performance.now();
  await cdp.send('Page.navigate', { url: base + page }, sessionId);
  for (let i = 0; i < 300 && !loaded; i++) await sleep(50);
  r.loadMs = loaded ? Math.round(performance.now() - t0) : null;
  // Frame times while the page sits idle, then image sizes against their drawn size.
  const ev = await cdp.send('Runtime.evaluate', { awaitPromise: true, returnByValue: true, expression: `new Promise(res => {
    const t = []; let last = performance.now(); const end = last + ${IDLE_MS};
    function f(now) { t.push(now - last); last = now; if (now < end) requestAnimationFrame(f); else done(); }
    function done() {
      const imgs = [...document.images].filter(i => i.naturalWidth && i.clientWidth)
        .map(i => ({ src: i.currentSrc.split('/').slice(3).join('/'), nat: i.naturalWidth + 'x' + i.naturalHeight, drawn: i.clientWidth + 'x' + i.clientHeight,
                     ratio: +(i.naturalWidth / i.clientWidth).toFixed(1) })).filter(i => i.ratio >= 2);
      res({ frames: t.slice(1), imgs });
    }
    requestAnimationFrame(f); })` }, sessionId);
  const v = ev.result?.value || { frames: [], imgs: [] };
  const fr = v.frames.sort((a, b) => a - b);
  r.frames = fr.length ? { n: fr.length, avg: +(fr.reduce((a, b) => a + b, 0) / fr.length).toFixed(1),
    p99: +fr[Math.min(fr.length - 1, Math.floor(fr.length * 0.99))].toFixed(1), worst: +fr[fr.length - 1].toFixed(1) } : null;
  r.bigImages = v.imgs;
  const met = await cdp.send('Performance.getMetrics', {}, sessionId);
  r.heapMB = +(met.metrics.find(m => m.name === 'JSHeapUsedSize').value / 1048576).toFixed(1);
  cdp.handlers.splice(cdp.handlers.indexOf(h), 1);
  await cdp.send('Target.closeTarget', { targetId });
  return r;
}

const server = await startServer();
const base = `http://127.0.0.1:${server.address().port}/`;
const edge = await startEdge();
const cdp = new Cdp(edge.ws);
await cdp.open();
const results = {};
try {
  for (const page of pageList()) {
    const runs = [];
    for (let i = 0; i < RUNS; i++) runs.push(await measure(cdp, base, page));
    const loads = runs.map(x => x.loadMs ?? Infinity).sort((a, b) => a - b);
    const last = runs[runs.length - 1];
    results[page] = { loadMedMs: loads[Math.floor(loads.length / 2)], loadWorstMs: loads[loads.length - 1], kb: Math.round(last.bytes / 1024),
      requests: last.requests, external: last.external, heapMB: last.heapMB, frames: last.frames,
      errors: [...new Set(runs.flatMap(x => x.errors))], warnings: [...new Set(runs.flatMap(x => x.warnings))],
      failed: [...new Set(runs.flatMap(x => x.failed))], bigImages: last.bigImages };
    const p = results[page];
    console.log(`${page.padEnd(32)} load ${String(p.loadMedMs).padStart(5)} ms (worst ${p.loadWorstMs})  ${String(p.kb).padStart(6)} KB  ${p.requests} req (${p.external} ext)  ` +
      `frames ${p.frames ? p.frames.avg + '/' + p.frames.p99 + '/' + p.frames.worst : '-'}  heap ${p.heapMB} MB  err ${p.errors.length}  fail ${p.failed.length}  bigimg ${p.bigImages.length}`);
  }
} finally {
  cdp.ws.close(); edge.proc.kill(); server.close();
}
const vals = Object.values(results);
const sum = { pages: vals.length, totalKB: vals.reduce((a, p) => a + p.kb, 0), worstLoad: Math.max(...vals.map(p => p.loadWorstMs)),
  pagesWithErrors: vals.filter(p => p.errors.length).length, failedRequests: vals.reduce((a, p) => a + p.failed.length, 0) };
console.log('SUMMARY ' + JSON.stringify(sum));
if (OUT) fs.writeFileSync(OUT, JSON.stringify({ date: new Date().toISOString(), runs: RUNS, summary: sum, pages: results }, null, 2));
