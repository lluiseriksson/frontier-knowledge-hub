# An Efficient 1/4-Competitive Prophet Inequality for Subadditive Combinatorial Allocations (`arXiv:2612.11643`)

- **Cycle:** `#2002` | **Contrib:** `#18513` | **Sweep:** `#20009`
- **Opportunity ID:** `OPP-2026-12-08-20039`
- **Domain:** `Algorithmic Game Theory & Online Combinatorial Allocation (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_subadditive_prophet_quarter.py`](./verify_subadditive_prophet_quarter.py) — `CHECKS=260`, `OVERALL: ALL PASS`, `CERT_SHA256=79231f897720b057a86fe646fccc612d46b0ecffd549c507fffdfd553284caa6`
- **Lean 4.36.0 Module:** [`lean/SubadditiveProphetQuarter.lean`](./lean/SubadditiveProphetQuarter.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Certifies Euler-series ex-ante prophet benchmarks (1 - 2/e^2 + 1/e^3), arrival telescoping decompositions, and 1/4-competitive subadditive charging.

- Verified 260 exact-Q Taylor Euler bounds, telescoping survival steps, and full 2^4x2^4 combinatorial subadditivity & monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including cappedVal_le_sum, quarter_prophet_charge, and stepDrop_telescope_two (ALL_ZERO_BAD)
