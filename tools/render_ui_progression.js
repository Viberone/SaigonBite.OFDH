// Render the UI progression of one key screen per main use case: sketch -> wireframe -> mock-up (the prototype is
// captured from the running application by capture_ui.js). Reads docs/figma/*.html, writes docs/ui-progression/*.png.
// Run from the Part2 folder:  node tools/render_ui_progression.js
const fs = require("fs");
const path = require("path");
const os = require("os");
const { spawn } = require("child_process");
const puppeteer = require("puppeteer-core");

const ROOT = path.resolve(__dirname, "..");
const OUT = path.join(ROOT, "docs", "ui-progression");
const EDGE = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe";
// [html file, screen id, max height of the captured area in CSS px]
const SCREENS = [
  ["uc03", "uc03-1-choose-hub", 700], ["uc03", "uc03-2-hub-busy", 700], ["uc03", "uc03-3-order-form", 900],
  ["uc03", "uc03-4-price", 700], ["uc03", "uc03-5-receipt", 800],
  ["uc15", "uc15-1-voucher-list", 700], ["uc15", "uc15-2-voucher-form", 800], ["uc15", "uc15-3-voucher-form-errors", 800],
  ["uc15", "uc15-4-voucher-edit-active", 800], ["uc15", "uc15-5-voucher-details-draft", 700], ["uc15", "uc15-6-voucher-details-active", 700],
  ["uc10", "uc10-1-shipper-board", 700], ["uc10", "uc10-2-confirm-delivery", 700], ["uc10", "uc10-3-wrong-cash", 700],
  ["uc16", "uc16-1-reports", 900],
];
const WOBBLE = `<svg width="0" height="0" style="position:absolute"><filter id="wobble"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="7" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" scale="2.6" xChannelSelector="R" yChannelSelector="G"/></filter></svg>`;

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const profile = fs.mkdtempSync(path.join(os.tmpdir(), "prog-edge-"));
  const port = 9300 + Math.floor(Math.random() * 500);
  const edge = spawn(EDGE, ["--headless=new", `--user-data-dir=${profile}`, `--remote-debugging-port=${port}`, "--no-first-run", "about:blank"], { stdio: "ignore" });
  let browser;
  for (let i = 0; i < 40 && !browser; i++) { await new Promise((r) => setTimeout(r, 250)); try { browser = await puppeteer.connect({ browserURL: `http://127.0.0.1:${port}`, defaultViewport: null }); } catch { /* retry */ } }
  const page = await browser.newPage();
  await page.setViewport({ width: 1400, height: 1000, deviceScaleFactor: 1.5 });
  const css = fs.readFileSync(path.join(__dirname, "ui_modes.css"), "utf8");
  for (const [file, id, maxH] of SCREENS) {
    await page.goto("file:///" + path.join(ROOT, "docs", "figma", file + ".html").split(path.sep).join("/"));
    await page.addStyleTag({ content: css });
    await page.evaluate((svg) => document.body.insertAdjacentHTML("afterbegin", svg), WOBBLE);
    for (const mode of ["sketch", "wire", "mockup"]) {
      await page.evaluate((m) => { document.body.classList.remove("sketch", "wire"); if (m !== "mockup") document.body.classList.add(m); }, mode);
      const main = await page.$(`#${id} .main`);
      const box = await main.boundingBox();
      await page.screenshot({
        path: path.join(OUT, `${id}_${mode}.png`), captureBeyondViewport: true,
        clip: { x: box.x, y: box.y, width: box.width, height: Math.min(box.height, maxH) },
      });
      console.log("ok  ", `${id}_${mode}`);
    }
  }
  await browser.close();
  edge.kill();
})().catch((e) => { console.error(e); process.exit(1); });
