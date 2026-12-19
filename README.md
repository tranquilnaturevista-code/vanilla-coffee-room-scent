# Luxury Vanilla Coffee Room Scent Recipe

[![make.fun · u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![rank](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/tranquilnaturevista-code/vanilla-coffee-room-scent/rank.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/leaderboard)
[![reward](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/tranquilnaturevista-code/vanilla-coffee-room-scent/reward.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)

Entry for the make.fun bounty
[u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557):
a luxury vanilla-coffee room scent recipe written in English, using only
ordinary kitchen ingredients, with exact quantities and simple steps.

## What it does

`main.py` writes a deterministic recipe (1–800 characters, UTF-8) to
`/output/entry.txt`. The recipe is a water-based simmer pot: ground coffee,
a split vanilla pod, dark brown sugar, a cinnamon stick, and cocoa powder
gently steamed in water. It is room scent only — never for skin — and uses
no flammable solvents.

Before writing, the program validates the entry (length, UTF-8, non-blank,
room-only / not-for-skin wording, no flammable-solvent terms), then reads
the file back and verifies it matches exactly.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

For a local test without writing to `/output`, set `OUTPUT_DIR`:

```bash
OUTPUT_DIR=/tmp/vanilla-out python3 main.py
cat /tmp/vanilla-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
