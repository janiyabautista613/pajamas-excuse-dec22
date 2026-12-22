# The Funniest One-Line Excuse for Wearing Pajamas All Day

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/janiyabautista613/pajamas-excuse-dec22/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/janiyabautista613/pajamas-excuse-dec22/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)

> The delivery guy saw me in pajamas at noon, so it's a character arc now — if I change before dinner, he'll think a better man moved in.

![Preview of the excuse on a pajama-day card](screenshots/preview.png)

## Why it works

Most pajama excuses blame the laundry. This one blames **continuity**.
Once a witness has seen you in pajamas at noon, changing clothes stops
being hygiene and becomes a plot hole: the same delivery guy is coming
back at dinner, and a sudden outfit upgrade would tell him a more
successful man has taken over the apartment. The joke is specific
(noon, dinner, one recurring witness), painfully human (we have all
performed "this is just how I live" for a stranger at the door), and
the twist lands in the last five words — *a better man moved in*.

- **One line, 135 characters** — inside the 1–200 character gate.
- **A whole day in one sentence** — noon to dinner, no costume change.
- **No setup wasted** — every clause raises the stakes of getting dressed.

## How to run

```bash
python3 -P -s main.py
```

This writes the line (UTF-8, one line, trailing newline) to
`/output/entry.txt` and prints it. The same text lives in
[`line.txt`](line.txt) for easy reading, and a test keeps the two in sync.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

The suite checks the gate (1–200 characters, single line, no surrounding
quotes, UTF-8), that `main.py` writes exactly the line to the target path,
that `line.txt` matches, and that the default output is `/output/entry.txt`.

## Preview

`screenshots/preview.png` is rendered by `tools/make_preview.py` (Pillow):

```bash
python3 tools/make_preview.py
```

## About

Entry for the [make.fun](https://make.fun) bounty
**"The Funniest One-Line Excuse for Wearing Pajamas All Day"**
(`u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76`):
a program writes exactly one line of text to `/output/entry.txt`, and a
pairwise judge picks the funniest, most human, most original excuse.
Bounty page:
<https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76>

## License

MIT — see [LICENSE](LICENSE) (`SPDX-License-Identifier: MIT`).
