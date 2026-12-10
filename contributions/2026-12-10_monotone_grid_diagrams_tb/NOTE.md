# Monotone simplification of grid diagrams (`arXiv:2612.09626`)

- **Cycle:** `#2879` | **Contrib:** `#23644` | **Sweep:** `#26225`
- **Opportunity ID:** `OPP-2026-12-10-26130`
- **Domain:** `Low-Dimensional & Contact Topology, Legendrian Grid Diagrams (math.GT)`
- **Python Verifier (`-W error`):** [`verify_monotone_grid_diagrams.py`](./verify_monotone_grid_diagrams.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=198c392c327cd14dbd73d300ad4899e29526efbf6b1f1af2517bfe5b6b23470d`
- **Lean 4.36.0 Module:** [`MonotoneGridDiagramsTB.lean`](./MonotoneGridDiagramsTB.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact +1 cancellation in Legendrian connected-sum defects, Dynnikov-Prasolov formula -alpha(R) = tb(L_+R) + tb(L_-R), MinSpec sumset additivity, and K10n27 size 10 > 9 obstruction.

- Verified 3 exact-integer/sumset suites covering K10n27 (-17, 7) defect=1 obstruction, connected-sum defect additivity, and unknot grid size 2
- Formalized 20 Init-only Lean 4.36.0 theorems including connected_sum_defect_additive, grid_defect_from_tb_defects, and k10n27_fails_monotone_9_lt_10 (ALL_ZERO_BAD)
