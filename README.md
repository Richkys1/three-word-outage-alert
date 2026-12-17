# Three-Word Outage Alert

[![make.fun](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/Richkys1/three-word-outage-alert/rank.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/Richkys1/three-word-outage-alert/reward.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

One three-word production outage alert with a brief parenthetical reason,
written for the
[The Funniest Three-Word Production Outage Alert](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
bounty on make.fun.

> Error Page Thriving (only thing in prod that scales)

Everything else fell over, but the error page is having the best day of its
life — the one part of production that happily handles the extra traffic.

## How it works

`main.py` (Python 3, stdlib only, no network) writes the alert to
`/output/entry.txt`. The entry is 52 characters, UTF-8 — inside the
competition's 1–140 character gate, with exactly three words before the
parenthesis.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Referral

Referral code: `xmc7n7gx`

## License

MIT — see [LICENSE](LICENSE).
