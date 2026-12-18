"""Entry text: a Node 22 JSON cleanup program (stdin to stdout).

Keeps the first record per id, sorts survivors by numeric id
ascending (negatives included), preserves every field.
"""

import os

PROGRAM = """import { readFileSync } from 'node:fs';
const rows = JSON.parse(readFileSync(0, 'utf8'));
const seen = new Set();
const kept = []; // first record per id wins
for (const row of rows) {
  if (!seen.has(row.id)) { seen.add(row.id); kept.push(row); }
}
kept.sort((a, b) => a.id - b.id);
process.stdout.write(JSON.stringify(kept));
"""


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(PROGRAM)
    print(PROGRAM)


if __name__ == "__main__":
    main()
