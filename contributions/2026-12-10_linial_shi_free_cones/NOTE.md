# Explicit Bases for All Free Cones over Linial--Shi Intermediate Arrangements of Type A_{l-1} (`arXiv:2612.09575`)

- **Cycle:** `#2896` | **Contrib:** `#23661` | **Sweep:** `#26242`
- **Opportunity ID:** `OPP-2026-12-10-26147`
- **Domain:** `Combinatorics & Hyperplane Arrangements (math.CO)`
- **Python Verifier (`-W error`):** [`verify_linial_shi_cones.py`](./verify_linial_shi_cones.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5965a3674a6ce3f05e1e7ffd058d2eb1fd871a1a914d1043ca831c7349e518a8`
- **Lean 4.36.0 Module:** [`LinialShiFreeCones.lean`](./LinialShiFreeCones.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Braid/Linial/Shi hyperplane counts, intermediate A[p, q] super-rank dimensions dim U_j^ess[p,q], Suyama-Yoshinaga discrete summation Faulhaber polynomials, and finite-difference cocycle rules.

- Verified 3 exact integer/polynomial suites covering Type-A arrangements for l=3..8, Faulhaber power sums (deg 0..3), and cocycle differences F(v+s) - F(v)
- Formalized 20 Init-only Lean 4.36.0 theorems including discrete_sum_linear_closed, sr_essential_dim_pos, and cocycle_diff_plus1 (ALL_ZERO_BAD)
