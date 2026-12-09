# Sweep #24211 — Bounds and extremal structure of codes with consecutive even distances in Hamming spaces (`arXiv:2612.10234`, Cycle #2645)

- **Date:** 2026-12-09
- **Paper:** *Bounds and extremal structure of codes with consecutive even distances in Hamming spaces*, `arXiv:2612.10234` (`Combinatorics & Information Theory, Hamming Codes (math.CO, cs.IT)`)
- **Contribution:** [#21880 — `contributions/2026-12-09_even_distance_hamming_ball_bounds/NOTE.md`](../contributions/2026-12-09_even_distance_hamming_ball_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24116` | **Verifier SHA-256:** `fbb65aef308de4f8f196054fc566c08195ff5dc98cee9ec1aed74ba03499d639`
- **Verification:** **CLEAN PASS** — `python -W error verify_even_distance_hamming_ball_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EvenDistanceHammingBallBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-integer parity-extension doubling, Kleitman diameter bound monotonicity, and D_t threshold A_2(2t+2, t) = 2^(2t) checks
- Formalized 20 Init-only Lean 4.36.0 theorems including parity_lift_odd_matches_two_ceil, subcrit_below_threshold, and crit_half_sum_rule (ALL_ZERO_BAD)
