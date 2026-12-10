# Sweep #29854 — Directed Feedback Vertex Set has No Polynomial Kernel (`arXiv:2612.15451`, Cycle #3393)

- **Date:** 2026-12-10
- **Paper:** *Directed Feedback Vertex Set has No Polynomial Kernel*, `arXiv:2612.15451` (`Data Structures and Algorithms (cs.DS); Discrete Mathematics (cs.DM)`)
- **Contribution:** [#26763 — `contributions/2026-12-10_dfvs_no_polynomial_kernel/NOTE.md`](../contributions/2026-12-10_dfvs_no_polynomial_kernel/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29759` | **Verifier SHA-256:** `c00761c74ec5cff3552640acc7a2b22daa9f02cbbf227fde54e3bfc94be88b15`
- **Verification:** **CLEAN PASS** — `python -W error verify_dfvs_no_polynomial_kernel.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DfvsNoPolynomialKernel.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact kernelization suites confirming PPT quadratic-parameter bounds, degree-3 bipartite DAG witness peeling, and selector tree pathwidth
- Formalized 20 Init-only Lean 4.36.0 theorems including pathwidth_ten_k_plus_four, fvs_certificate_gap, and orientation_total_degree (ALL_ZERO_BAD)
