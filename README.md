# GraftArena — Graft. Fight. Win.

![GraftArena](evidence/hero.png)

Build a battle bot by grafting modules from **8 languages** — Python brain,
Node reflexes, Go shield — into one fighter. No APIs, no DTOs, no glue code:
the Python battle engine is hosted through **Graftcode Gateway** and called
from Node.js as if it were a local npm module.

**▶ Play now:** https://agungvg.github.io/graft-arena/
**🎬 Demo video:** [evidence/demo.mp4](evidence/demo.mp4)

## How it works

```
services/arena_brain.py     plain Python class, public methods only
        │  gg --modules ./services        (Graftcode Gateway)
        ▼
@graft/graft-arena-brain    generated strongly-typed client
        │  ArenaBrain.battle(42, [...], [...])
        ▼
consumer/call-arena.mjs     Node.js — calls Python like a local function
web/engine.js + index.html  playable browser arena (1:1 JS mirror)
```

1. **Host the brain** (per [Graftcode docs](https://docs.graftcode.com/quick-start/expose-backend/python)):
   ```bash
   curl -fsSL https://grft.dev/get/gg | sh   # install Graftcode Gateway
   gg --modules ./services --port 8080
   ```
   Gateway discovers `ArenaBrain.catalog / bot_stats / battle` and prints
   install commands for npm, PyPI, NuGet, Maven and more.
2. **Consume from Node** with the printed command, e.g.
   `npm install --registry https://grft.dev/<GUID>__free @graft/graft-arena-brain`,
   then `node consumer/call-arena.mjs`.
3. **Play in the browser** — open `index.html` (or the live link). Pick 3 of
   8 grafts, fight a rival bot, build a streak, download a share card.

## The game

- 8 grafts, one per language: Python, Node.js, Go, Java, .NET, C++, Ruby, PHP
- Polyglot bonus: every extra language grafted adds +2 ATK — mixing pays
- Deterministic battles: same seed + same loadouts = same fight, everywhere
- Streaks, local leaderboard, share-card PNG, confetti victory

## Proof

- `python3 -m unittest tests.test_parity -v` — 4 tests, including
  **Python ≡ JS parity**: identical winner, rounds, HP and full log across
  5 seed/loadout cases ([evidence/test-output.txt](evidence/test-output.txt)).
  CI runs the same suite on every push (`.github/workflows/tests.yml`).
- Demo video frames are rendered from a real `ArenaBrain.battle(42, ...)` run.

## Honest status

The `gg` gateway run + generated-client call are written to the official
Graftcode docs but **not yet executed** in our sandbox: the gateway binary
download was flagged by an execution-risk check and awaits owner approval.
Everything else — engine, parity tests, playable web arena, video — is
executed and verified. First step after approval: run `gg`, install the
Graft, run `consumer/call-arena.mjs`, record it.

## Built for

[Graft Hacks](https://spaces.geekroom.co.in/hackathons/graft-hacks) —
Geek Room × Graftcode, $1,000 prize pool. Registration closes
15 Jan 2027, submissions by 31 Jan 2027. Every submission must use
Graftcode for at least one integration — ours is the Python→Node battle call.
