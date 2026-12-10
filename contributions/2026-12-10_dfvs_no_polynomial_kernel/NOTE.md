# Directed Feedback Vertex Set has No Polynomial Kernel (`arXiv:2612.15451`)

- **Cycle:** `#3393` | **Contrib:** `#26763` | **Sweep:** `#29854`
- **Opportunity ID:** `OPP-2026-12-10-29759`
- **Domain:** `Data Structures and Algorithms (cs.DS); Discrete Mathematics (cs.DM)`
- **Python Verifier (`-W error`):** [`verify_dfvs_no_polynomial_kernel.py`](./verify_dfvs_no_polynomial_kernel.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c00761c74ec5cff3552640acc7a2b22daa9f02cbbf227fde54e3bfc94be88b15`
- **Lean 4.36.0 Module:** [`DfvsNoPolynomialKernel.lean`](./DfvsNoPolynomialKernel.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies PPT parameter bound k <= 6n^2 + n + 2 & pathwidth <= 10k + 4 (thm:main, lem:widthD), explicit degree-3 bipartite oriented graph DAG peeling leaving 2 disjoint 4-cycles hit by FVS {A0, A2}, and binary selector tree vertex/pathwidth counts (lem:selector, lem:pw).

- Verified 3 exact kernelization suites confirming PPT quadratic-parameter bounds, degree-3 bipartite DAG witness peeling, and selector tree pathwidth
- Formalized 20 Init-only Lean 4.36.0 theorems including pathwidth_ten_k_plus_four, fvs_certificate_gap, and orientation_total_degree (ALL_ZERO_BAD)
