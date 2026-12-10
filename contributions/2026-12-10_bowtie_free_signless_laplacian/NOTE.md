# Maximum signless Laplacian spectral radius of bowtie-free graphs and characterization of extremals (`arXiv:2612.08666`)

- **Cycle:** `#3247` | **Contrib:** `#25502` | **Sweep:** `#28373`
- **Opportunity ID:** `OPP-2026-12-10-28278`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_bowtie_free_signless_laplacian.py`](./verify_bowtie_free_signless_laplacian.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3919ef5f4343bdfd78dfb13e42f6a55061aeea3acb8b713917ace2e4a8234da3`
- **Lean 4.36.0 Module:** [`BowtieFreeSignlessLaplacian.lean`](./BowtieFreeSignlessLaplacian.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies signless Laplacian edge quadratic form X^T Q(G) X = sum (X_u + X_v)^2 and extremal q(C_4) = 4 (eq11, r2), theta(1, 2^k) equitable quotient characteristic sign-change interval (k+3, k+4) for k >= 2 (thm:r1), and neighborhood degree bound M(v) <= k+3 (eq2, eq10).

- Verified 3 exact combinatorial-spectral suites confirming C_4 extremal q = 4, theta(1, 2^k) eigenvalue bracketing via exact polynomial evaluation, and edge-neighborhood bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including quotient_poly_at_k_plus_3, quotient_poly_at_k_plus_4, and c4_degree_uniform_quad (ALL_ZERO_BAD)
