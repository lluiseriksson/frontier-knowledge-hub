# On the Dynamical Information Contained in Finite Koopman Models (`arXiv:2612.09023`)

- **Cycle:** `#3110` | **Contrib:** `#25000` | **Sweep:** `#27791`
- **Opportunity ID:** `OPP-2026-12-10-27696`
- **Domain:** `Dynamical Systems / Numerical Analysis (math.DS; math.NA)`
- **Python Verifier (`-W error`):** [`verify_finite_koopman_ident.py`](./verify_finite_koopman_ident.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5b46c2291698ee18ce6d3f5e99b78b59fff2d4d0d74299da86dc5d0ecec7270b`
- **Lean 4.36.0 Module:** [`FiniteKoopmanIdent.lean`](./FiniteKoopmanIdent.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact subinterval moment formula a^3/12 + a*(m - 1/2)^2, finite Galerkin matrix convex-combination trace linearity eq:entropy-common-combination, and peripheral eigen-certificate cor:ergodicity-mixing.

- Verified 3 exact-Q finite-Koopman suites confirming partition additivity of centered second moments summing to 1/12, Markov trace preservation, and invariant multiplicity witness
- Formalized 20 Init-only Lean 4.36.0 theorems including interval_second_moment_cleared, midpoint_variance_nonneg, and koopman_subspace_monotone (ALL_ZERO_BAD)
