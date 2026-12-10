# Boundary Conditions, Structural Stability, and Attractivity of Fornasini--Marchesini Systems (`arXiv:2612.09267`)

- **Cycle:** `#3027` | **Contrib:** `#24542` | **Sweep:** `#27263`
- **Opportunity ID:** `OPP-2026-12-10-27168`
- **Domain:** `Dynamical Systems (math.DS)`
- **Python Verifier (`-W error`):** [`verify_fornasini_marchesini.py`](./verify_fornasini_marchesini.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=999dc2cccc534a956a17ac5a6570a0ffd5af0e7fe79d1b0d0ac2b5c3356efe45`
- **Lean 4.36.0 Module:** [`FornasiniMarchesini2D.lean`](./FornasiniMarchesini2D.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact 2D Fornasini-Marchesini grid recursion vs fundamental-matrix W_{p,q} boundary representation eq:FM / eq:representation, geometric shell decay sum ||W_{p,q}|| <= rho^{p+q} eq:uniform-bound, and trivial radial attractivity when A=B=0 prop:bounded-radial.

- Verified 3 exact-Q 2x2 matrix suites over 5x5 lattice matching eq:representation boundary sums against 2D recursion and verifying contractive shell decay
- Formalized 20 Init-only Lean 4.36.0 theorems including fm_rep_two_one, fm_rep_one_two, and fm_pascal_weight_step (ALL_ZERO_BAD)
