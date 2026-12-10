# Sweep #26213 — On the arithmetic of Krull monoids with small class groups (`arXiv:2612.09651`, Cycle #2867)

- **Date:** 2026-12-10
- **Paper:** *On the arithmetic of Krull monoids with small class groups*, `arXiv:2612.09651` (`Additive Combinatorics & Ring Theory, Krull Monoids C_4^3 (math.CO)`)
- **Contribution:** [#23632 — `contributions/2026-12-10_krull_monoids_davenport_c4_cube/NOTE.md`](../contributions/2026-12-10_krull_monoids_davenport_c4_cube/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26118` | **Verifier SHA-256:** `94298a8ea40decf73508bab41f76afc0fab35580578909f0d9c28aa54798db63`
- **Verification:** **CLEAN PASS** — `python -W error verify_krull_c4_cube.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KrullMonoidsC4Cube.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact finite-group suites covering exhaustive 1024-subset zero-sum minimality of U1, U2, U3 in C_4^3 and F_2^3 projection determinants
- Formalized 20 Init-only Lean 4.36.0 theorems including rank_three_formula_3n_minus_2, davenport_c4_cube_monotone, and lifting_coordinate_sum_parity (ALL_ZERO_BAD)
