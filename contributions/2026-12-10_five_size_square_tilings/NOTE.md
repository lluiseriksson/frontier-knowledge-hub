# Unilateral and Equitransitive Tilings by Squares of Five Sizes (`arXiv:2612.08705`)

- **Cycle:** `#3232` | **Contrib:** `#25487` | **Sweep:** `#28358`
- **Opportunity ID:** `OPP-2026-12-10-28263`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_five_size_square_tilings.py`](./verify_five_size_square_tilings.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=77971b4b16ecdc230d4b63692c8c25560ca93df08cbad1db6889fa3dc630d79e`
- **Lean 4.36.0 Module:** [`FiveSizeSquareTilings.lean`](./FiveSizeSquareTilings.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies parametric 5-square unilateral tiling families E_1, D_6, C_1, N_1 strictly ordered 0 < a < b < c < d < e eq:e1/eq:nf-one, corona incidence nullspace M s = 0 eq:corona-parameter-domain, and q-2 interior neighbor counts.

- Verified 3 exact-Q square-tiling suites confirming strict 5-size ordering across E_1/D_6/C_1/N_1, corona matrix nullspace M s = 0, and non-vortex side neighbors
- Formalized 20 Init-only Lean 4.36.0 theorems including n1_family_strict_order, d6_family_strict_order, and interior_side_neighbors (ALL_ZERO_BAD)
