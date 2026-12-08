# Best AI Shorts Formula — Lock Hook, Caption & Retention

[![Competition](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![Rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/gateof21th/kairn-shorts-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![Reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/gateof21th/kairn-shorts-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

Entry for the make.fun bounty [Best AI Shorts Formula — Lock Hook, Caption & Retention](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703).

## What this is

`main.py` writes one text to `/output/entry.txt`: a complete, rerunnable
formula for AI Shorts of 60 seconds or under, compressed to the gate's
280-character cap in a telegraphic style where every token is a setting.
It is applied beat by beat to the example Short, *"I Let My AI Farm a
Testnet While I Slept"* (30 s, faceless).

## The formula, expanded

- **HOOK 0-2s** — Open on the wallet (balance) screen, the result first.
  First line: *"Earned asleep — then panic."* The open loop: the final
  total is planted in frame 1 but only revealed at 0:27, so the viewer
  watches to close it.
- **CAPTIONS** — Word-by-word karaoke captions, Anton 88px, low-third of
  the frame. Gold highlight on numbers and verbs only — the payoff words
  (what was earned, what the agent *did*) — never on filler.
- **RETENTION MAP** (second ranges → the agent's overnight actions):
  2-8s the 02:00 action; 8-14s the 03:30 action with the named re-hook
  *"greedy"* (the agent overreaches); 14-20s the 05:00 action; 20-25s the
  one thing that went wrong; 25-28s the balance reveal that pays off the
  loop; 28-30s frame 1 replays under tomorrow's question, looping the
  Short back into its own start.
- **TOOL CHAIN** — Runway at 9:16 to generate, ElevenLabs (11Labs) at
  1.1x speed to voice, CapCut to caption and cut. Same settings every
  run, so tomorrow's Short is the same kind of Short.
- **SERIES** — The same three locks carry over daily: identical opening
  frame, identical caption system, and the end-question slot that the
  next day's Short answers.

## Run

```sh
python3 main.py   # writes /output/entry.txt (279 chars, UTF-8)
```

## License

MIT — see `LICENSE`.
