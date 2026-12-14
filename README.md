# The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You

[![make.fun bounty](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/hiepbui91/alarm-clock-excuse-20261214/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/hiepbui91/alarm-clock-excuse-20261214/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)

A tiny deterministic Python program that writes one funny English line
(at most 200 characters) — the excuse an alarm clock gave for not waking
its owner, in the alarm clock's own voice — to `entry.txt`.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/alarm-out python3 -P -s main.py
cat /tmp/alarm-out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the program writes to `/output/entry.txt`.
Pure Python standard library, no dependencies.

## License

MIT
