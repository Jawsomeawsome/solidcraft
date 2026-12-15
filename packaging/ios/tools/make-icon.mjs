// Draws the placeholder 3dfusion Studio app icon (an orange isometric block on slate) as an opaque
// 1024 px PNG, with no dependencies:  node packaging/ios/tools/make-icon.mjs <out.png>
// Replace the PNG with real artwork when there is some; the App Store needs it opaque and square.
import { deflateSync } from "node:zlib";
import { writeFileSync } from "node:fs";

const SIZE = 1024, SS = 3;
const out = process.argv[2];
if (!out) { console.error("usage: make-icon.mjs <out.png>"); process.exit(1); }

const T = [512, 190], TR = [792, 351], BR = [792, 673], B = [512, 834], BL = [232, 673], TL = [232, 351], C = [512, 512];
const faces = [
  { points: [T, TR, C, TL], colour: [255, 184, 82] },
  { points: [TL, C, B, BL], colour: [255, 138, 31] },
  { points: [C, TR, BR, B], colour: [214, 104, 0] },
];
const inside = (points, x, y) => {
  let hit = false;
  for (let i = 0, j = points.length - 1; i < points.length; j = i++) {
    const [xi, yi] = points[i], [xj, yj] = points[j];
    if ((yi > y) !== (yj > y) && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) hit = !hit;
  }
  return hit;
};
const top = [52, 58, 72], bottom = [22, 25, 33];

const row = SIZE * 3 + 1, raw = Buffer.alloc(row * SIZE);
for (let y = 0; y < SIZE; y++) {
  const t = y / (SIZE - 1), bg = top.map((c, i) => c + (bottom[i] - c) * t);
  for (let x = 0; x < SIZE; x++) {
    const sum = [0, 0, 0];
    for (let sy = 0; sy < SS; sy++) for (let sx = 0; sx < SS; sx++) {
      const px = x + (sx + 0.5) / SS, py = y + (sy + 0.5) / SS;
      const face = faces.find((f) => inside(f.points, px, py));
      const colour = face ? face.colour : bg;
      sum[0] += colour[0]; sum[1] += colour[1]; sum[2] += colour[2];
    }
    const at = y * row + 1 + x * 3;
    for (let i = 0; i < 3; i++) raw[at + i] = Math.round(sum[i] / (SS * SS));
  }
}

const crcTable = Array.from({ length: 256 }, (_, n) => {
  let c = n;
  for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  return c >>> 0;
});
const crc = (bytes) => {
  let c = 0xffffffff;
  for (const b of bytes) c = crcTable[(c ^ b) & 0xff] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
};
const chunk = (type, data) => {
  const body = Buffer.concat([Buffer.from(type, "ascii"), data]);
  const head = Buffer.alloc(4), tail = Buffer.alloc(4);
  head.writeUInt32BE(data.length);
  tail.writeUInt32BE(crc(body));
  return Buffer.concat([head, body, tail]);
};
const header = Buffer.alloc(13);
header.writeUInt32BE(SIZE, 0);
header.writeUInt32BE(SIZE, 4);
header[8] = 8; header[9] = 2; // 8 bits a channel, RGB: no alpha
writeFileSync(out, Buffer.concat([
  Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]),
  chunk("IHDR", header),
  chunk("IDAT", deflateSync(raw, { level: 9 })),
  chunk("IEND", Buffer.alloc(0)),
]));
console.log(`wrote ${out}`);
