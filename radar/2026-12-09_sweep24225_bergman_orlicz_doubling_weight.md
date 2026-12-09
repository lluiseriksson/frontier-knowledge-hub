# Sweep #24225 — Small Hankel operators on Bergman--Orlicz spaces with doubling weights (`arXiv:2612.10194`, Cycle #2659)

- **Date:** 2026-12-09
- **Paper:** *Small Hankel operators on Bergman--Orlicz spaces with doubling weights*, `arXiv:2612.10194` (`Complex Variables, Bergman-Orlicz Function Spaces (math.CV)`)
- **Contribution:** [#21894 — `contributions/2026-12-09_bergman_orlicz_doubling_weight/NOTE.md`](../contributions/2026-12-09_bergman_orlicz_doubling_weight/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24130` | **Verifier SHA-256:** `48805606a1a0d84d37939f4d49f0af39569b7cc3794f3744553e7e2410155794`
- **Verification:** **CLEAN PASS** — `python -W error verify_bergman_orlicz_doubling_weight.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BergmanOrliczDoublingWeight.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q power-weight doubling constant (C1 = 8), reverse-doubling ratio (C2 = 27), and dyadic trajectory convergence checks
- Formalized 20 Init-only Lean 4.36.0 theorems including dyadic_gap_halving, reverse_step_gt_r, and power_tail_cubic_doubling (ALL_ZERO_BAD)
