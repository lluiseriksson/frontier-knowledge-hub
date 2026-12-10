# Sweep #28358 — Unilateral and Equitransitive Tilings by Squares of Five Sizes (`arXiv:2612.08705`, Cycle #3232)

- **Date:** 2026-12-10
- **Paper:** *Unilateral and Equitransitive Tilings by Squares of Five Sizes*, `arXiv:2612.08705` (`Combinatorics (math.CO)`)
- **Contribution:** [#25487 — `contributions/2026-12-10_five_size_square_tilings/NOTE.md`](../contributions/2026-12-10_five_size_square_tilings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28263` | **Verifier SHA-256:** `77971b4b16ecdc230d4b63692c8c25560ca93df08cbad1db6889fa3dc630d79e`
- **Verification:** **CLEAN PASS** — `python -W error verify_five_size_square_tilings.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FiveSizeSquareTilings.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q square-tiling suites confirming strict 5-size ordering across E_1/D_6/C_1/N_1, corona matrix nullspace M s = 0, and non-vortex side neighbors
- Formalized 20 Init-only Lean 4.36.0 theorems including n1_family_strict_order, d6_family_strict_order, and interior_side_neighbors (ALL_ZERO_BAD)
