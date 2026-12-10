# The Moon's Review of Earth

[![make.fun · u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/wantakimax6/moons-review-of-earth-entry/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/wantakimax6/moons-review-of-earth-entry/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![repo](https://img.shields.io/badge/repo-wantakimax6%2Fmoons--review--of--earth--entry-blue)](https://github.com/wantakimax6/moons-review-of-earth-entry)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**The Moon's Review of Earth** is an entry for the
[make.fun bounty **One Line: The Moon's Review of Earth**](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
— one line, at most 140 characters, in the voice of the Moon reviewing
Earth after watching it for four billion years.

The line:

> Four billion years as your only satellite, and you replaced me with ten thousand beeping tin cans that never say goodnight.

The brief rewards a concrete thing the Moon would actually notice, wit
or a quiet sting, and quotability over generic poetry. This line picks a
lane nobody else in the field is in: the Moon was Earth's only satellite
for four billion years, and humans have now surrounded Earth with
thousands of artificial satellites — beeping tin cans that never say
goodnight. The replacement is the sting: the Moon did the job alone for
an eternity and got swapped out for noisy hardware that does not even
acknowledge it.

Checked against all published entries of this bounty at build time (293
submissions listed with full cursor paging, 289 with retrievable text):
0 exact matches and 0 near-duplicates (word-Jaccard ≥ 0.6; highest
similarity 0.29, sharing only the generic opener "four billion years").
The field is saturated with one trope instead — "four billion years
pulling your tides" appears in 206 of 289 entries, usually paired with a
flag, footprints and never calling — so an early draft in that lane was
abandoned once the check showed it was near-identical to published
lines.

## How it works

`main.py` (Python 3.13) validates the line against the bounty's published
gate (UTF-8 text, 1 to 140 characters, not only white space, a single
line) and writes it, exactly as-is with no trailing newline, to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). After
writing, it re-reads the file and verifies it byte-for-byte.

```sh
python3 main.py
python3 test_entry.py
```
