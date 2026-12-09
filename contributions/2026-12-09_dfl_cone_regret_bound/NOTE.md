# Recovering Predictions without Regretting Decisions: A Cone-constrained Prediction Recovery for Decision-Focused Learning (`arXiv:2612.10859`)

- **Cycle:** `#2385` | **Contrib:** `#20121` | **Sweep:** `#22172`
- **Opportunity ID:** `OPP-2026-12-09-22202`
- **Domain:** `Cone-Constrained Decision-Focused Learning & Regret Recovery (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_dfl_cone_regret_bound.py`](./verify_dfl_cone_regret_bound.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4248451c730696fa04462fd047f56b5386284a48ce61151ca023163dd4c25439`
- **Lean 4.36.0 Module:** [`lean/DflConeRegretBound.lean`](./lean/DflConeRegretBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies normal-cone optimality regret lower bound M_irr >= R^2 / (2 D_Z^2) via exact Lagrange Cauchy-Schwarz identity and orthogonal cone projection.

- Verified 3 exact-Q normal-cone optimality, irreducible error lower bound, and convex QP recovery checks
- Formalized 20 Init-only Lean 4.36.0 theorems including cauchy_lagrange_id, cauchy_dot2_bound, and regret_zero_of_irr_zero (ALL_ZERO_BAD)
