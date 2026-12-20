// Prints the film's sound events (EXPLAINER_META.events) as JSON.
import { launchHeadlessBrowser } from "../../core/render/browser.mjs";
import { startStaticServer } from "../../core/render/server.mjs";
import path from "node:path"; import { fileURLToPath } from "node:url";
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const srv = await startStaticServer({ rootDir: root }); const browser = await launchHeadlessBrowser();
const page = await browser.newPage();
await page.goto(`${srv.baseUrl}/films/kebapci-yalcin-papercut/index.html?capture=1&aspect=9:16`, { waitUntil: "networkidle" });
await page.waitForFunction(() => window.READY === true, null, { timeout: 30000 });
console.log(JSON.stringify(await page.evaluate(() => window.EV || window.EXPLAINER_META.events)));
await browser.close(); await srv.close();
