# Nonconservativity of CT^- over PS (`arXiv:2612.11590`)

- **Cycle:** `#1772` | **Contrib:** `#17943` | **Sweep:** `#19334`
- **Opportunity ID:** `OPP-2026-12-08-19364`
- **Domain:** `Mathematical Logic & Proof Theory (math.LO)`
- **Python Verifier (`-W error`):** [`verify_nonconservativity_ct_minus_ps.py`](./verify_nonconservativity_ct_minus_ps.py) — `CHECKS=83`, `OVERALL: ALL PASS`, `CERT_SHA256=21b5f47eba78ccb465aca4d058b88f7ba15625c5d8358f3a5e981f7e198e4262`
- **Lean 4.36.0 Module:** [`lean/NonconservativityCtMinusPs.lean`](./lean/NonconservativityCtMinusPs.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes nonconservativity of compositional truth CT^- over Peano Arithmetic with Satisfaction PS via blockwise factorial selector functions on n = c! intervals.

- Verified exact selector index schedules Case 1/2/3 across n = c! blocks, pairwise disjointness on 0 <= r < m, and endpoint containment <= 2n
- Formalized 20 Init-only Lean 4.36.0 theorems covering period-matching identities, selector upper bounds, and factorial growth separations (ALL_ZERO_BAD)
