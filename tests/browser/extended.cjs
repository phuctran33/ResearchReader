// Run from the repository root. Each scenario uses its own disposable paper.
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const { spawn, execFileSync } = require('node:child_process');
const fs = require('node:fs');
const path = require('node:path');
const { once } = require('node:events');
const { createInterface } = require('node:readline');
const os = require('node:os');

const cases = ['chat-composer', 'reader-dock-references', 'paper-note-layout', 'paper-note-quotes',
  'paper-note-sources', 'paper-note-workspace', 'reader-dock', 'appearance'];

async function runCase(browser, url, name, index) {
  const context = await browser.newContext({ locale: 'zh-CN', viewport: { width: 1440, height: 1000 } });
  try {
    const page = await context.newPage();
    page.setDefaultTimeout(15000);
    await page.route('**/chat', route => route.request().method() === 'POST'
      ? route.fulfill({ body: '{"thread":"test"}\n{"t":"mock response"}\n{"done":true,"id":"mock"}\n' })
      : route.fulfill({ json: { models: [{ id: 'mock', label: 'Mock', ready: true, engine: 'openai' }],
        default: 'mock', threads: [] } }));
    await page.goto(url + '/read/sample' + index);
    await page.waitForSelector('#b-p1-1 .zh');
    const file = path.join(__dirname, name + '.cjs');
    // The Playwright CLI scenarios are bare arrow functions in the test tree.
    const run = name.startsWith('paper-note') ? require('node:vm').runInThisContext(fs.readFileSync(file, 'utf8')) : require(file);
    const result = await run(page);
    await page.waitForFunction(() => PR.store.pending === 0);
    console.log('PASS', name, result);
  } finally {
    await context.close();
  }
}

async function main() {
  const python = process.env.PYTHON || (process.platform === 'win32' ? '.venv/Scripts/python.exe' : 'python3');
  const home = fs.mkdtempSync(path.join(os.tmpdir(), 'researchreader-test-'));
  const env = { ...process.env, RESEARCHREADER_HOME: home, EASYREAD_SYSTEM_LANG: 'zh-CN', PYTHONUTF8: '1' };
  delete env.EASYREAD_LIBRARY;
  delete env.COREAD_LIBRARY;
  let backend, browser, url, timer;
  try {
    execFileSync(python, ['-m', 'tests.helpers.reader_fixture', home, String(cases.length)], { env });
    backend = spawn(python, ['-m', 'easyread', 'serve', '--port', '0'], {
      env, windowsHide: true, stdio: ['ignore', 'pipe', 'inherit'],
    });
    timer = setTimeout(() => backend.kill(), 30000);
    const [line] = await once(createInterface({ input: backend.stdout }), 'line');
    clearTimeout(timer);
    url = line.match(/http:\/\/127\.0\.0\.1:\d+/)[0];
    browser = await chromium.launch({ executablePath: process.env.CHROME_PATH });
    for (const [i, name] of cases.entries()) {
      try { await runCase(browser, url, name, i); }
      catch (error) { console.error('FAIL', name, error); process.exitCode = 1; }
    }
  } finally {
    clearTimeout(timer);
    await browser?.close();
    if (backend && backend.exitCode === null) {
      try {
        const { token } = await (await fetch(url + '/api/library')).json();
        const res = await fetch(url + '/api/shutdown', { method: 'POST', body: '{}',
          headers: { 'Content-Type': 'application/json', 'X-Token': token } });
        if (!res.ok) backend.kill();
      } catch { backend.kill(); }
      if (backend.exitCode === null) await once(backend, 'exit');
    }
    fs.rmSync(home, { recursive: true, force: true, maxRetries: 3 });
  }
}

main().catch(error => { console.error(error); process.exitCode = 1; });
