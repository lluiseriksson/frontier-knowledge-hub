# A Note on IYB Groups (`arXiv:2612.11565`)

- **Cycle:** `#1776` | **Contrib:** `#17947` | **Sweep:** `#19338`
- **Opportunity ID:** `OPP-2026-12-08-19368`
- **Domain:** `Group Theory & Quantum Yang-Baxter Braces (math.GR)`
- **Python Verifier (`-W error`):** [`verify_iyb_groups_order_384.py`](./verify_iyb_groups_order_384.py) — `CHECKS=7`, `OVERALL: ALL PASS`, `CERT_SHA256=6e45b9e817853b3f4075d58bf94e3b8d3ac397acc8a30fb1684f4d59411af10a`
- **Lean 4.36.0 Module:** [`lean/IybGroupsOrder384.lean`](./lean/IybGroupsOrder384.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves 384 is the smallest order of a solvable non-IYB group via Hall-subgroup local brace criteria and an explicit order-1944 (3^5 semidirect D_4) centralizer obstruction C_P(s) != C_P(rs).

- Constructed the full 243-element class-3 3-group P with exact D_4 semidirect action (|G|=1944) and proved |C_P(r)|=3, C_P(s) exponent 3, and C_P(rs) ~= C_9 (exponent 9)
- Formalized 20 Init-only Lean 4.36.0 theorems for 384 = 128*3 and 1944 = 243*8 factorizations, Hall coprimality, centralizer separation, and additive brace reduction (ALL_ZERO_BAD)
