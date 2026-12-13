# makefun-config-excuse-1213
[![make.fun · u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/theo1603/makefun-config-excuse-1213/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/theo1603/makefun-config-excuse-1213/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

A one-line excuse for adding a 400-line config file just to print hello world:

> I added 400 lines of YAML so 'hello world' can vary by environment — when prod says 'hello outage', we blame the config, not the code, like a real enterprise.

## Run

```sh
python3 main.py
```

Writes the line plus a trailing newline to `/output/entry.txt` (falling back to `./output/entry.txt`), validates it is 1–300 characters on one line, and reads it back byte-for-byte. Python standard library only, no network, deterministic.
