# Sweep #29861 — Distributed Hybrid Feedback for Global Nash Equilibrium Seeking in Attitude Games on SO(3) (`arXiv:2612.15444`, Cycle #3400)

- **Date:** 2026-12-10
- **Paper:** *Distributed Hybrid Feedback for Global Nash Equilibrium Seeking in Attitude Games on SO(3)*, `arXiv:2612.15444` (`Systems and Control (eess.SY)`)
- **Contribution:** [#26770 — `contributions/2026-12-10_so3_hybrid_nash_games/NOTE.md`](../contributions/2026-12-10_so3_hybrid_nash_games/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29766` | **Verifier SHA-256:** `c79216adfa61e9f683d311c582bc5e9ea330c8e2d85dbc29310cceefd731156f`
- **Verification:** **CLEAN PASS** — `python -W error verify_so3_hybrid_nash_games.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true So3HybridNashGames.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q SO(3) attitude-game suites confirming Rodrigues R^T R = I_3, det = 1, Frobenius-chordal metric equivalence, and 7/5 weighted potential synergy-gap jump
- Formalized 20 Init-only Lean 4.36.0 theorems including frob_chordal_equivalence, cayley_cos_sum_norm, and synergy_gap_strict_descent (ALL_ZERO_BAD)
