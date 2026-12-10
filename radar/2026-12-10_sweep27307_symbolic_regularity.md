# Sweep #27307 — The Regularity Function of Symbolic Powers of Homogeneous Ideals (`arXiv:2612.09107`, Cycle #3071)

- **Date:** 2026-12-10
- **Paper:** *The Regularity Function of Symbolic Powers of Homogeneous Ideals*, `arXiv:2612.09107` (`Commutative Algebra & Algebraic Geometry (math.AC; math.AG)`)
- **Contribution:** [#24586 — `contributions/2026-12-10_symbolic_regularity/NOTE.md`](../contributions/2026-12-10_symbolic_regularity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27212` | **Verifier SHA-256:** `a4949fa5c30804af40bebd527bcb7c3858223ac246eaa6a3ec1f8e55388f0c90`
- **Verification:** **CLEAN PASS** — `python -W error verify_symbolic_regularity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SymbolicPowerRegularity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q commutative-algebra suites confirming integer integrality of n^2/4+9n/2+1 (even) and n^2/4+5n+3/4 (odd), palindromic polynomial expansions, and Eisenstein conjugate product X^6 + Y^6
- Formalized 20 Init-only Lean 4.36.0 theorems including even_reg_cleared_formula, odd_reg_cleared_formula, and top_basis_total_degree (ALL_ZERO_BAD)
