# It Works on My Machine: One Line Excuse

[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/renprayoga/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/renprayoga/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016):
a program that prints one line of at most 200 characters — the
excuse right after "it works on my machine", when it works nowhere
else.

## The line

> It works on my machine: it has the undocumented March .env, my timezone, and a cache older than our intern. Production met the truth at 9:04 a.m., live, in front of the CEO.

173 characters, one line. A confession, not a shrug: three exact
things that differed (the undocumented March .env, the timezone, a
cache older than the intern), the exact hour it broke, and the
exact person watching.

## How it works

`main.py` writes the line to `/output/entry.txt` (no trailing
newline, so the gate counts exactly the 173 characters) and also
prints it to stdout. It asserts the line is one line of 1–200
characters before writing. No network, no dependencies, no input.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
