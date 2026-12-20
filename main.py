import os

# The entry text: a complete Node program (main.mjs) that deduplicates CSV
# rows. One read, one pass, one Set of whole lines: the header is printed
# once unchanged, exact duplicate data rows are dropped keeping the first
# occurrence in original order, a single trailing empty line is ignored,
# and every output line ends with a newline.
TEXT = """import { readdirSync, readFileSync, writeFileSync } from 'node:fs';

// main.mjs — deduplicate CSV rows, keeping first occurrences in order.
const input = readdirSync('/input').find((name) => name.endsWith('.in'));
const lines = readFileSync(`/input/${input}`, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line

const seen = new Set();
const kept = lines.length ? [lines[0]] : []; // header, printed once unchanged
for (let i = 1; i < lines.length; i++) {
  const row = lines[i];
  if (!seen.has(row)) {
    seen.add(row);
    kept.push(row);
  }
}
writeFileSync(`/output/${input.slice(0, -3)}.out`, kept.join('\\n') + '\\n');
"""


def main():
    print(TEXT)
    for output_dir in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if output_dir and os.path.isdir(output_dir):
            with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(TEXT)
            break


if __name__ == "__main__":
    main()
