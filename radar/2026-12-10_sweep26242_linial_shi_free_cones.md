# Sweep #26242 — Explicit Bases for All Free Cones over Linial--Shi Intermediate Arrangements of Type A_{l-1} (`arXiv:2612.09575`, Cycle #2896)

- **Date:** 2026-12-10
- **Paper:** *Explicit Bases for All Free Cones over Linial--Shi Intermediate Arrangements of Type A_{l-1}*, `arXiv:2612.09575` (`Combinatorics & Hyperplane Arrangements (math.CO)`)
- **Contribution:** [#23661 — `contributions/2026-12-10_linial_shi_free_cones/NOTE.md`](../contributions/2026-12-10_linial_shi_free_cones/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26147` | **Verifier SHA-256:** `5965a3674a6ce3f05e1e7ffd058d2eb1fd871a1a914d1043ca831c7349e518a8`
- **Verification:** **CLEAN PASS** — `python -W error verify_linial_shi_cones.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LinialShiFreeCones.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact integer/polynomial suites covering Type-A arrangements for l=3..8, Faulhaber power sums (deg 0..3), and cocycle differences F(v+s) - F(v)
- Formalized 20 Init-only Lean 4.36.0 theorems including discrete_sum_linear_closed, sr_essential_dim_pos, and cocycle_diff_plus1 (ALL_ZERO_BAD)
