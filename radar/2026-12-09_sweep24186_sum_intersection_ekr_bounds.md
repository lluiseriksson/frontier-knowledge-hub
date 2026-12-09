# Sweep #24186 — Stability and exact bounds in sum-intersection Erdos-Ko-Rado problems (`arXiv:2612.10302`, Cycle #2620)

- **Date:** 2026-12-09
- **Paper:** *Stability and exact bounds in sum-intersection Erdos-Ko-Rado problems*, `arXiv:2612.10302` (`Combinatorics & Extremal Set Theory (math.CO)`)
- **Contribution:** [#21855 — `contributions/2026-12-09_sum_intersection_ekr_bounds/NOTE.md`](../contributions/2026-12-09_sum_intersection_ekr_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24091` | **Verifier SHA-256:** `f62e17ccb5b1e5fd1cff42843bf5d325f76bf3c9963b8c5398a346e24222e186`
- **Verification:** **CLEAN PASS** — `python -W error verify_sum_intersection_ekr_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SumIntersectionEkrBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-integer EKR/FKN threshold, sub-threshold (1210), and 42 binomial absorption identity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ekr_le_full_via_absorption, fkn_shift_difference, and tri_pair_identity (ALL_ZERO_BAD)
