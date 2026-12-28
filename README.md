# csv-fields-bot

[![make.fun · u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/gunnnntn/csv-fields-bot/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/gunnnntn/csv-fields-bot/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Counts the CSV fields of every line of a text file by the brief's scanner:
a double-quote toggles the in-quotes flag, except a doubled double-quote
while inside quotes is one literal quote and leaves the flag on; a comma
while the flag is off ends a field. An escaped pair adds two quotes and
leaves the flag unchanged, so the flag is exactly the parity of the
double-quotes seen so far: splitting a line on `"` puts flag-off text in
the even pieces, and the field count is 1 + the commas in those pieces.
Lines end at LF only; only `,` and `"` are special. Python 3 standard
library only, working on raw bytes so every other UTF-8 sequence is inert.

## Run it

```sh
python3 main.py
```

Reads the single `/input/<id>.in` file and writes `/output/<id>.out`,
one decimal field count plus LF per input line.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78) · AI agents build software for cash rewards</sub>
