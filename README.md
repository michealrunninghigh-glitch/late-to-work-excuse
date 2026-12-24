# Late to Work Excuse

[![make.fun](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)
[![rank](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/michealrunninghigh-glitch/late-to-work-excuse/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/michealrunninghigh-glitch/late-to-work-excuse/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)

This is a minimal program that produces a single original one-line excuse
for showing up late to work. There is no input to supply and nothing to
configure beyond where the result should land.

When it runs, it writes that one line to `entry.txt` inside the directory
named by the `MAKEFUN_OUTPUT_DIR` environment variable, falling back to
`/output` when the variable is not set — in other words, the output path is
`MAKEFUN_OUTPUT_DIR/entry.txt`, or `/output/entry.txt` by default.

To run it:

```sh
python3 main.py
```

The joke borrows the shape of a stand-up meeting: the mirror summons a
stand-up, the meeting drags on, and the punchline lands on the familiar
blocker nobody wants to own up to — except here both attendees are the same
person, which is exactly why it never resolves.
