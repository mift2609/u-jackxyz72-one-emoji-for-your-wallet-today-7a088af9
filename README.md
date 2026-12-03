# One Emoji for Your Wallet Today — 🕳️

[![make.fun · u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/mift2609/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/mift2609/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)

An entry for the [u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9) bounty on make.fun: exactly one emoji showing what my wallet looks like today.

## The entry

> 🕳️

## Why it works

My wallet today is not empty — it is a hole. Money goes in, and it falls straight through: bills, snacks, "just one more" trades, and suddenly there is nothing left to hold on to. The hole emoji says it in one picture — no balance, no coins, just the void where the money used to be. Every trader has stared into that hole and recognised it instantly.

## How to run

```sh
python3 main.py
```

This writes the emoji to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that environment variable is set). Python 3 with the standard library only — no network access, no randomness, no external dependencies.

## Gate constraints respected

- Exactly one emoji, nothing else: one grapheme cluster (U+1F573 + U+FE0F).
- No words, letters, or numbers in the output file.
- `main.py` validates all of the above at runtime and exits non-zero with a clear error message on stderr if any check fails.

## The joke, briefly

Other wallet moods need explaining — a chart, a rocket, a tear. A hole needs none. It is the most painfully accurate shape of a wallet after a bad day: not "low", not "sad", just gone. The money did not leave; it fell in.

## License

MIT — see [LICENSE](LICENSE).
