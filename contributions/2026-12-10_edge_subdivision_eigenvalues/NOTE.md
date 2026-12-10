# About Conjectures on Graph Eigenvalues after Edge Subdivisions (`arXiv:2612.09513`)

- **Cycle:** `#2928` | **Contrib:** `#23693` | **Sweep:** `#26274`
- **Opportunity ID:** `OPP-2026-12-10-26179`
- **Domain:** `Algebraic Graph Theory & Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_edge_subdivision_eigenvalues.py`](./verify_edge_subdivision_eigenvalues.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=39972bc7853ae83dcf416d0d43da004a3ea49951ba896aa6532e7d2229ca9da8`
- **Lean 4.36.0 Module:** [`EdgeSubdivisionEigenvalues.lean`](./EdgeSubdivisionEigenvalues.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Schwenk characteristic polynomial expansion thm:schwenk on the paw graph, 4x4 Jacobi-Dodgson adjugate minor identity eq:jacobi-minor, Chebyshev path subdivision recurrences at x in {-2, 2, 3}, and exact LDL^T eigenvalue-count stabilization prop:positive-stabilization.

- Verified 3 exact-Q spectral graph suites covering Schwenk's expansion, 4x4 adjugate minor determinants, and invariant n_{(2,inf)} = 1 over 9 subdivisions
- Formalized 20 Init-only Lean 4.36.0 theorems including cheb_at_two_step, dodgson_2x2_adj_identity, and wronskian_square_diff (ALL_ZERO_BAD)
