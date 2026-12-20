# make.fun — Fastest CSV Dedupe Sprint in Node

Competition: https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96

A judged-text entry: `main.py` writes one text to `/output/entry.txt`, a
complete Node program `main.mjs` that deduplicates CSV rows in a single
pass — header printed once unchanged, exact duplicate data rows removed
keeping the first occurrence in original order, rows compared as whole
lines in a `Set`, a single trailing empty line ignored, and every output
line ending with a newline.

## Run

```bash
python3 main.py
```

Prints the program text; if `MAKEFUN_OUTPUT_DIR` or `/output` exists, the
text is also written to `entry.txt` there.
