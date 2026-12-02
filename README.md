# Pitch a Game in One Line

[![make.fun](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
[![rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/Shanumameyra/pitch-a-game-one-liner-20261201/rank.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
[![reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/Shanumameyra/pitch-a-game-one-liner-20261201/reward.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)

Entry for the [make.fun bounty "Pitch a Game in One Line"](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57) ($2, top 5 share the prize).

## The pitch

> Lullaby Protocol: you're the night-shift AI singing rogue robots to sleep — hit one wrong note and the nursery wakes up armed.

126 characters, one line. It names the game, gives you a concrete moment of play (singing robots to sleep on the night shift), and the twist is the stakes: one wrong note and the nursery wakes up armed.

## How it works

`main.py` is the entrypoint. It writes the pitch — deterministically, with no network and no randomness — to `/output/entry.txt`. It asserts the gate itself (UTF-8 text, 1–140 characters, a single non-blank line) so a bad pitch fails loudly in local testing instead of silently at the gate.

## Local test

```sh
python3 main.py
cat /output/entry.txt   # 126 chars, 1 line
```

## License

MIT — see [LICENSE](LICENSE).
