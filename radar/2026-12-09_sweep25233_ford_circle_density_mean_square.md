# Sweep #25233 — A mean-square lower bound for the Ford-circle density (`arXiv:2612.09915`, Cycle #2777)

- **Date:** 2026-12-09
- **Paper:** *A mean-square lower bound for the Ford-circle density*, `arXiv:2612.09915` (`Analytic Number Theory & Horocycle Equidistribution, Ford-Circle Density (math.NT)`)
- **Contribution:** [#22797 — `contributions/2026-12-09_ford_circle_density_mean_square/NOTE.md`](../contributions/2026-12-09_ford_circle_density_mean_square/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25138` | **Verifier SHA-256:** `3845a6c81d50eac309cd5a96680020d3926650351a135075074c86f6145d44eb`
- **Verification:** **CLEAN PASS** — `python -W error verify_ford_circle_density.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FordCircleDensity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering dilation weights (1/2, -7/8, 7/16, -1/16) -> C_q coeffs [1, -7, 14, -8], all 528 pairs in Farey F_10 (32 tangencies), and drift invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including fordTangentGap_factor, fordTangentGap_disjoint_of_ge1, and mollifierOp_shift_inv (ALL_ZERO_BAD)
