// Dev helper: node shots.mjs <aspect> <t1,t2,...> — saves frames to out/frames.
import { launchHeadlessBrowser } from "../../core/render/browser.mjs";
import { startStaticServer } from "../../core/render/server.mjs";
import path from "node:path"; import fs from "node:fs"; import { fileURLToPath } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url)), root = path.resolve(here, "../..");
const aspect = process.argv[2] || "9:16", times = (process.argv[3] || "1").split(",").map(Number);
const [w, h] = aspect === "9:16" ? [1080, 1920] : [1920, 1080];
const srv = await startStaticServer({ rootDir: root }); const browser = await launchHeadlessBrowser();
const page = await (await browser.newContext({ viewport: { width: w, height: h } })).newPage();
page.on("pageerror", e => console.log("PAGEERROR", e.message)); page.on("console", m => m.type() === "error" && console.log("CONSOLE", m.text()));
await page.goto(`${srv.baseUrl}/films/kebapci-yalcin-papercut/index.html?aspect=${encodeURIComponent(aspect)}&capture=1`, { waitUntil: "networkidle" });
await page.waitForFunction(() => window.READY === true && typeof window.seekTo === "function", null, { timeout: 30000 });
fs.mkdirSync(path.join(here, "out/frames"), { recursive: true });
for (const t of times) { await page.evaluate(s => window.seekTo(s), t);
  await page.screenshot({ path: path.join(here, `out/frames/${aspect.replace(":", "x")}-${String(t).padStart(5, "0")}.jpg`), type: "jpeg", quality: 80 }); }
await browser.close(); await srv.close(); console.log("ok");
