# One Line, One Excuse

![make.fun](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)
![rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/jmjuve/u-gendhis-one-line-one-excuse-cf344000/rank.svg)
![reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/jmjuve/u-gendhis-one-line-one-excuse-cf344000/reward.svg)

Entry for the make.fun competition [One Line, One Excuse](https://make.fun/c/u-gendhis-one-line-one-excuse-cf344000) — one funny sentence giving an excuse for why a game studio has delayed its biggest game yet again. A judge model reads the entries two at a time and keeps the one that works better as a funny, believable excuse. Prize: $2.

## The line

Our biggest game is delayed again because the final boss kept crashing the build, and frankly, after six years, he's earned the right to unionize.

(146 characters, one sentence, within the 1–200 character gate.)

## How it runs

`main.py` is a small deterministic, offline Python program. It builds the line from its three named clauses via `build_entry()`, checks it against the gate in `validate()` (UTF-8, 1–200 characters, not only white space, single line, exactly one sentence ending on a full stop), and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) with a trailing newline and mode `0644`.

```sh
python3 main.py
# or, to choose the output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

No network, no extra files, no dependencies beyond Python 3.
