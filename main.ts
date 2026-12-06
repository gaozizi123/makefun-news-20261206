// make.fun news-image-20261206 entry program.
// Written fresh in this build session on 2026-12-06.
// Copies the finished newspaper image next to this file to /output/entry.png.
// The image is entry-v9.png: 35 stories of Sunday 6 December 2026 (UTC),
// 13 of them illustrated, drawn by render-v9.py in this same session.
import { copyFileSync, mkdirSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry-v9.png");
const outDir = "/output";
const target = join(outDir, "entry.png");

if (!existsSync(source)) {
  console.error(`Missing finished image: ${source}`);
  process.exit(1);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
console.log(`Wrote ${target} from ${source}`);
