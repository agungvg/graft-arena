# Graft Hacks — Submission Draft (DO NOT SUBMIT YET)

Verified rules (spaces.geekroom.co.in/hackathons/graft-hacks, checked 2026-12-26):
- Prize pool $1,000 shared by winning teams (split announced before final);
  certificates for every team submitting a working project
- Register by 15 Jan 2027 11:59 PM IST · problem statements live 15 Jan ·
  submit by 31 Jan 2027 11:59 PM IST · Round 1 mentoring/elimination 20 Feb ·
  final livestream demo + judging 27 Feb 2027
- Free, online, global, teams 1–4, any Graftcode-supported language,
  mixing languages encouraged
- **Every submission must use Graftcode for at least one integration**
  between modules/services/runtimes
- NOTE: problem statements only drop 15 Jan — re-check fit then before submitting.

## Project name
GraftArena — Graft. Fight. Win.

## One-liner
Build a battle bot by grafting modules from 8 languages; a Python brain
hosted on Graftcode Gateway decides every fight, called from Node like a
local function — zero APIs, zero DTOs, zero glue.

## Links
- Play: https://agungvg.github.io/graft-arena/
- Repo: https://github.com/agungvg/graft-arena
- Video: evidence/demo.mp4 in repo (upload to YouTube before submit)

## What we built
Playable browser arena (pick 3 of 8 language grafts, animated battles,
streaks, leaderboard, share card) on top of a deterministic battle engine
written once in Python (`services/arena_brain.py`), exposed via
`gg --modules ./services`, consumed from Node via the generated
`@graft/graft-arena-brain` client. Browser runs a 1:1 JS mirror;
Python≡JS parity is test-proven (4 tests, CI on every push).

## Graftcode integration (the required one)
Python `ArenaBrain.battle()` → Graftcode Gateway → strongly-typed npm Graft
→ Node consumer calls it as a local method. No REST routes/DTOs/SDK written.

## Honest gaps before submit
1. `gg` run not yet executed (sandbox execution-risk flag on the binary;
   needs owner approval) — then record the real Python→Node call for the
   final demo and update README status.
2. Re-check problem statements on 15 Jan; adapt pitch if a track fits better.
3. Register on Spaces before 15 Jan (owner action), submit by 31 Jan.
