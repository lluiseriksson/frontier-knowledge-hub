# The Regularity Function of Symbolic Powers of Homogeneous Ideals (`arXiv:2612.09107`)

- **Cycle:** `#3071` | **Contrib:** `#24586` | **Sweep:** `#27307`
- **Opportunity ID:** `OPP-2026-12-10-27212`
- **Domain:** `Commutative Algebra & Algebraic Geometry (math.AC; math.AG)`
- **Python Verifier (`-W error`):** [`verify_symbolic_regularity.py`](./verify_symbolic_regularity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a4949fa5c30804af40bebd527bcb7c3858223ac246eaa6a3ec1f8e55388f0c90`
- **Lean 4.36.0 Module:** [`SymbolicPowerRegularity.lean`](./SymbolicPowerRegularity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact integer symbolic-power regularity formula reg I^{(n)} thm:symbolic-intro and g(n) eq:g for n=1..14, palindromic binary power expansion eq:coefficients, and Z[omega] norm identity lem:binary.

- Verified 3 exact-Q commutative-algebra suites confirming integer integrality of n^2/4+9n/2+1 (even) and n^2/4+5n+3/4 (odd), palindromic polynomial expansions, and Eisenstein conjugate product X^6 + Y^6
- Formalized 20 Init-only Lean 4.36.0 theorems including even_reg_cleared_formula, odd_reg_cleared_formula, and top_basis_total_degree (ALL_ZERO_BAD)
