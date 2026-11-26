// The World in One Day — Wednesday 25 November 2026 (news-image-20261125).
// The entry is the PNG beside this file: a one-page pictured broadsheet of
// the day's verified news, drawn by draw.py in this repository. This
// program validates the shipped PNG (signature, size, dimensions, chunk
// tail) and copies it byte-for-byte to the output directory, so both
// grading runs produce exactly the same bytes.

import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const png = readFileSync(join(here, "entry.png"));

function fail(msg: string): never {
  throw new Error(`entry.png invalid: ${msg}`);
}

// PNG signature: 89 50 4E 47 0D 0A 1A 0A.
const SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (png.length < 8 || SIG.some((b, i) => png[i] !== b)) fail("bad signature");
if (png.length > 1048576) fail(`too large: ${png.length} bytes over 1 MiB`);

// IHDR is the first chunk: width and height are big-endian uint32 at 16/20.
const width = png.readUInt32BE(16);
const height = png.readUInt32BE(20);
if (width > 1024 || height > 1024) fail(`too big: ${width}x${height}`);

// The file must end with the IEND chunk (length 0, type IEND, its CRC).
const tail = png.subarray(png.length - 12);
const iend = [0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4e, 0x44, 0xae, 0x42, 0x60, 0x82];
if (iend.some((b, i) => tail[i] !== b)) fail("missing IEND tail");

const sha = createHash("sha256").update(png).digest("hex");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "entry.png"), png);
console.log(`entry.png ${width}x${height} ${png.length} bytes sha256 ${sha}`);
