# Closed operator ideals on Lebesgue spaces and C[0,1] (`arXiv:2612.09688`)

- **Cycle:** `#2855` | **Contrib:** `#23245` | **Sweep:** `#25756`
- **Opportunity ID:** `OPP-2026-12-10-25661`
- **Domain:** `Functional Analysis & Operator Ideals, Lebesgue Spaces & C[0,1] (math.FA)`
- **Python Verifier (`-W error`):** [`verify_closed_ideals_lp.py`](./verify_closed_ideals_lp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6b70c05736b99016af6af55e6ac135ff2b030946e663109e370fa8a90caf9fac`
- **Lean 4.36.0 Module:** [`ClosedOperatorIdealsLp.lean`](./ClosedOperatorIdealsLp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies dyadic scale separation (1 + d_k + sum_{r<k} N_r)*2^k <= N_k, exact trace gap identity 1 - eta - (1 - 3*eta) = 2*eta, and Walsh entropy witness bounds.

- Verified 3 exact-Q suites covering dyadic scale growth N_1=6, N_2=40, trace floor gaps, and l_infty operator distance domination
- Formalized 20 Init-only Lean 4.36.0 theorems including scale_separation_implies_lt_nk, trace_gap_two_eta_identity, and lp_complement_non_hilbert (ALL_ZERO_BAD)
