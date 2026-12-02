[![make.fun](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![rank](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/konzlodon74-dot/rynskexcuse/rank.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![reward](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/konzlodon74-dot/rynskexcuse/reward.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
Bounty: https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707

# The Worst Excuse for Replying k

Writes a single-line excuse for replying "k" to a three-paragraph message.

## How it works
`main.py` holds the excuse in `EXCUSE_LINE`, validates it (single line, 1–280 chars, not whitespace-only, no control chars, UTF-8), creates `/output` if needed, and writes the line to `/output/entry.txt` as UTF-8 with no trailing newline.

## Run
```bash
python3 main.py
cat /output/entry.txt
```
