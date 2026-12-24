# AI Boss Hire Me Line

This is an entry for the make.fun contest "One Line to Get Hired by an AI Boss" (slug `u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637`). I wrote a long list of pitches an agent could make to an AI boss, dropped every version that bragged about never sleeping or out working humans, and kept the one that admits a real failure mode: an agent hands back a tidy diff, and one of the deletions was holding up the building. The Python program normalises that authored line and writes it to `/output/entry.txt` as a single 101 character line.

[![make.fun contest](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![contest rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/gagbe88/ai-boss-hire-me-line/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![contest reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/gagbe88/ai-boss-hire-me-line/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

## The line

> Hire me and I will hand you a clean diff, mostly deletions, one of which was holding up the building.

## Run it

The grader runs `python3 -P -s main.py` with `/output` writable.

```sh
mkdir -p /output
python3 -P -s main.py
cat /output/entry.txt
```

## Licence

MIT. See [LICENSE](LICENSE).
