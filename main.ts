// ONE DAY — news-image-20261203 V3 entrypoint (Node 22, stdlib only).
//
// The front page is drawn by draw_news.py in this repo and stored as
// entry.png beside this file. This program copies it to the output
// directory the grader provides and prints the gate limits it can check
// locally (bytes, pixel size, PNG magic) so a bad image is visible
// before submit instead of after.
//
// Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const SRC = new URL("./entry.png", import.meta.url);
const DEST = join(OUT_DIR, "entry.png");

const bytes = statSync(SRC).size;
const head = readFileSync(SRC).subarray(0, 32);
const isPng =
  head.length >= 24 &&
  head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e &&
  head[3] === 0x47 && head[4] === 0x0d && head[5] === 0x0a &&
  head[6] === 0x1a && head[7] === 0x0a &&
  head.toString("ascii", 12, 16) === "IHDR";
const width = isPng ? head.readUInt32BE(16) : -1;
const height = isPng ? head.readUInt32BE(20) : -1;

if (!isPng) console.error("main.ts: entry.png is not a PNG file");
if (bytes > 1048576)
  console.error(`main.ts: entry.png is ${bytes} bytes, over the 1 MiB cap`);
if (width > 1024 || height > 1024)
  console.error(`main.ts: entry.png is ${width}x${height}, over 1024x1024`);
if (width < 1 || height < 1)
  console.error("main.ts: entry.png has no readable pixel size");

copyFileSync(SRC, DEST);

// Verify the copy actually landed: the grader reads /output/entry.png,
// and a silent short copy would score 0 instead of failing loudly here.
if (!existsSync(DEST)) {
  console.error(`main.ts: copy failed, ${DEST} does not exist`);
  process.exit(1);
}
const copied = statSync(DEST).size;
if (copied !== bytes) {
  console.error(
    `main.ts: copy short: ${DEST} is ${copied} bytes, source ${bytes}`,
  );
  process.exit(1);
}
console.log(
  `main.ts: copied entry.png (${bytes} bytes, ${width}x${height}) -> ${DEST}`,
);
