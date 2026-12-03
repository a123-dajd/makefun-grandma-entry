# Explain make.fun to a Grandma — Entry

A submission for the make.fun bounty **"Explain make.fun to a Grandma"**
(https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38).

## What it does

Running `main.py` writes one short, warm, jargon-free explanation of
make.fun — written for a grandparent who has never heard of it — to
`/output/entry.txt` as UTF-8 plain text.

The entry text is 220 characters, within the bounty's 1–280 character limit,
with no trailing newline and no extra content.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

No dependencies beyond Python 3. When `/output` is not writable, the
program falls back to `./output/entry.txt` for local test runs.

## Files

- `main.py` — the entry program
- `output/entry.txt` — a generated sample of the exact submitted text
- `LICENSE` — MIT License
- `SESSION_RECORD.md` — a record of the AI session that created this entry

## License

MIT — see `LICENSE`.
