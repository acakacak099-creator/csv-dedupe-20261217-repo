import os

ENTRY = """import { readdirSync, readFileSync, writeFileSync } from 'node:fs';

// Fastest dedupe: one read, one pass, whole-line Set, header kept as-is.
const inputDir = process.env.MAKEFUN_INPUT_DIR || '/input';
const outputDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
const name = readdirSync(inputDir).find((file) => file.endsWith('.in'));
let text = readFileSync(`${inputDir}/${name}`, 'utf8');
if (text.endsWith('\\n')) text = text.slice(0, -1); // ignore trailing empty line
const [header, ...rows] = text.split('\\n');
const seen = new Set();
const kept = [header];
for (const row of rows) {
  const before = seen.size; // one Set lookup per row, no has()+add() pair
  seen.add(row);
  if (seen.size > before) kept.push(row);
}
writeFileSync(`${outputDir}/${name.slice(0, -3)}.out`, kept.join('\\n') + '\\n');
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
