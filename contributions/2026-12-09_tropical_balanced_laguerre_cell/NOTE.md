# Balanced metric potentials at the large complex structure limit (`arXiv:2612.10751`)

- **Cycle:** `#2443` | **Contrib:** `#20569` | **Sweep:** `#22675`
- **Opportunity ID:** `OPP-2026-12-09-22265`
- **Domain:** `Balanced Metric Potentials & Tropical Laguerre Cells (math.DG, hep-th, math.AG)`
- **Python Verifier (`-W error`):** [`verify_tropical_balanced_laguerre_cell.py`](./verify_tropical_balanced_laguerre_cell.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1598e69fcb0e735cef69e1e8c5c1cbc679e30931660663134121137c42f53200`
- **Lean 4.36.0 Module:** [`lean/TropicalBalancedLaguerreCell.lean`](./lean/TropicalBalancedLaguerreCell.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Laguerre cell subgradient rearrangement (a - b).(y - y') <= 0, nonneg tropical excess h_a >= 0, and n=3 projective monomial count 3*k.

- Verified 3 exact-Q Laguerre cell monotonicity, Dwork projective monomial count, and tropical envelope excess checks
- Formalized 20 Init-only Lean 4.36.0 theorems including laguerre_rearrangement, cell_excess_left_nonneg, and monom_count3_closed_form (ALL_ZERO_BAD)
