# Exact Tverberg Partitions and Colorful Caratheodory in Polynomial Time (`arXiv:2612.17339`)

- **Cycle:** `#3453` | **Contrib:** `#27208` | **Sweep:** `#30359`
- **Opportunity ID:** `OPP-2026-12-11-30264`
- **Domain:** `Data Structures and Algorithms (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_exact_tverberg_caratheodory.py`](./verify_exact_tverberg_caratheodory.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2d14cb8ecd8be94782b6455aca3b534a9745db5413f93c059ac07511c5ce82e7`
- **Lean 4.36.0 Module:** [`ExactTverbergCaratheodory.lean`](./ExactTverbergCaratheodory.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies general-(d,r) Tverberg threshold n0 = (r - 1)(d + 1) + 1 (eq:intro-threshold) & lifted ambient dimension equivalence N = (r - 2)n0 - 1 = D + (D + 1)(r - 3) (eq:TR3/eq:TR7), explicit exact rational Tverberg certificate (d=2, r=3), and eq:TR1 split-decoder height cancellations + Monte Carlo error boost.

- Verified 3 exact-Q computational-geometry suites confirming eq:TR3/TR7 dimension reduction, an exact 7-point 3-part rational Tverberg certificate, and eq:TR1 split decoding
- Formalized 20 Init-only Lean 4.36.0 theorems including tr3_tr7_dimension_identity, tr1_decode_t1_u0_coord, and threshold_strict_above_two_parts (ALL_ZERO_BAD)
