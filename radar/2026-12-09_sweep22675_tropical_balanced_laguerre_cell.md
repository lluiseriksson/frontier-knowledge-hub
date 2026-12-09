# Sweep #22675 — Balanced metric potentials at the large complex structure limit (`arXiv:2612.10751`, Cycle #2443)

- **Date:** 2026-12-09
- **Paper:** *Balanced metric potentials at the large complex structure limit*, `arXiv:2612.10751` (`Balanced Metric Potentials & Tropical Laguerre Cells (math.DG, hep-th, math.AG)`)
- **Contribution:** [#20569 — `contributions/2026-12-09_tropical_balanced_laguerre_cell/NOTE.md`](../contributions/2026-12-09_tropical_balanced_laguerre_cell/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22265` | **Verifier SHA-256:** `1598e69fcb0e735cef69e1e8c5c1cbc679e30931660663134121137c42f53200`
- **Verification:** **CLEAN PASS** — `python -W error verify_tropical_balanced_laguerre_cell.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TropicalBalancedLaguerreCell.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Laguerre cell monotonicity, Dwork projective monomial count, and tropical envelope excess checks
- Formalized 20 Init-only Lean 4.36.0 theorems including laguerre_rearrangement, cell_excess_left_nonneg, and monom_count3_closed_form (ALL_ZERO_BAD)
