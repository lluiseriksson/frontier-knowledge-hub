# On Akhmetiev's Analytic Invariant of 3-Component Links (`arXiv:2612.11543`)

- **Cycle:** `#1786` | **Contrib:** `#18297` | **Sweep:** `#19793`
- **Opportunity ID:** `OPP-2026-12-08-19823`
- **Domain:** `Geometric Topology & Knot Theory (math.GT)`
- **Python Verifier (`-W error`):** [`verify_akhmetiev_link_invariant.py`](./verify_akhmetiev_link_invariant.py) — `CHECKS=94`, `OVERALL: ALL PASS`, `CERT_SHA256=22d8b89b4b4d51421e2c61421bc2774ba5044dc8df8d3317012d3ea8d51c6778`
- **Lean 4.36.0 Module:** [`lean/AkhmetievLinkInvariant.lean`](./lean/AkhmetievLinkInvariant.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves ambient isotopy invariance and axiomatic uniqueness of Akhmetiev's 3-component link invariant M_L, deriving closed-form linking/triple-point formulas and Sato-Levine reductions.

- Verified full S_3 component-permutation symmetry of Theorem cor-main, Sato-Levine specialization at l12 = 0, Borromean reduction, and universal 12 * M_L integrality
- Formalized 20 Init-only Lean 4.36.0 theorems for S_3 cyclic/transposition linking invariance, Sato-Levine reduction, and denominator-12 scaling (ALL_ZERO_BAD)
