# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

[![make.fun bounty](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/rsronihasan5/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b-entry/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/rsronihasan5/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b-entry/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

Original entry for the make.fun bounty [Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b), built from scratch under @rsronihasan.

## Approach

Multiple full candidates were drafted and strictly scored against the brief (see `CANDIDATES.md`); only the strongest was kept, then doubled in concrete, checkable detail — specific numbers, steps and fixes rather than general advice — while staying inside the 800-character gate.

## Run

```bash
python3 main.py            # writes entry.txt to $MAKEFUN_OUTPUT_DIR or /output
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Python 3 standard library only. The script asserts the character gate before writing and never removes the output directory.

## Validation

`main.py` checks more than the character gate before writing anything:

- the entry is a non-empty string of 1–800 characters (778 as shipped);
- every structural marker the brief requires is present — the
  inspired-by disclaimer, the 10 ml batch, the 20% dilution, the
  14-day maceration, the one-note-per-batch rule, and the safety line;
- each of the five public notes appears with its weighed gram amount,
  so the recipe cannot silently degrade into a bare list of notes;
- the batch maths is re-derived at run time: the oils total 2.0 g,
  oils plus 8.0 g of alcohol total 10.0 g, and 2.0/10.0 is exactly
  the stated 20% dilution;
- after writing, `entry.txt` is read back and compared with the
  validated text, so a truncated or re-encoded write fails loudly.

The output directory (`$MAKEFUN_OUTPUT_DIR`, default `/output`) is
created if missing and never removed. Running against a fresh
directory and against an already-populated one produces byte-identical
`entry.txt` files (786 bytes in UTF-8), and unrelated files already in
the directory are left untouched.

## Revision note

This revision expanded the script's documentation (approach, scoring
summary, and output contract), split validation, output-directory
resolution, and writing into separate functions, added the run-time
batch-maths checks, and added the read-back comparison above. The
entry text itself is unchanged, character for character, from the
version that won the candidate judging in `CANDIDATES.md`.

## License

MIT — see `LICENSE`.
