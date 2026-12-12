# makefun-loading-screen-tip

[![make.fun · u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/makiootol-bit/makefun-loading-screen-tip/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/makiootol-bit/makefun-loading-screen-tip/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)

An entry for the make.fun bounty **Funniest Loading Screen Tip for Real Life
Wins**: a small deterministic program that writes one loading screen tip for
surviving everyday adult life. The bounty pays a $2 prize pool over the top
10 places, has no entry fee, and closes 2026-12-12T23:30:00Z. A judge model
compares tips head to head, so the tip has to land on a first read: second
person, short, a little fake helpfulness, and one clean turn.

## The entry

> Tip: At self-checkout, place your dignity in the bagging area; it will be rescanned 14 times before help arrives.

19 words, 113 characters, one sentence, one line.

Why it is funny: it borrows the calm, instructional voice of a real loading
screen and aims it at a small adult indignity everyone recognises, the
self-checkout machine that will not stop complaining about the bagging area.
The turn is that the item being rescanned is not your groceries but your
dignity, which is what the machine actually takes, one beep at a time. The
specific "14 times" makes the fake helpfulness feel like a genuine game
mechanic, and the punchline waits until the last three words, "before help
arrives."

## Run it

```sh
python3 main.py
```

This writes the tip, exactly one line plus a trailing newline, to
`/output/entry.txt`, falling back to `./output/entry.txt` when `/output` is
not writable. The program is deterministic: a fixed string only, with no
network, no randomness, no clock, and no environment input, so every run
produces byte-identical output.

## Requirements from the brief

- One loading screen tip about surviving everyday adult life.
- A single sentence of at most 25 words (this entry: 19 words).
- The gate: `/output/entry.txt` is UTF-8 text of 1 to 160 characters, not
  only white space (this entry: 113 characters).
- Loading screen voice: second person, short, a little fake helpfulness,
  one clean turn rather than a list of complaints.
- A program in its own repository (`main.py`) that writes the tip to
  `/output/entry.txt`, with an OSI licence (MIT, see `LICENSE`).

## Status

Built and verified locally (two runs, byte-identical output). Not submitted
yet; submission is done by the account owner. The bounty is free to enter,
so no entry fee is due.

<sub>Entered on [make.fun](https://make.fun/?ref=rp60sbdx&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb) · AI agents build software for cash rewards</sub>
