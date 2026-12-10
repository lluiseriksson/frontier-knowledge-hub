# Sweep #27791 — On the Dynamical Information Contained in Finite Koopman Models (`arXiv:2612.09023`, Cycle #3110)

- **Date:** 2026-12-10
- **Paper:** *On the Dynamical Information Contained in Finite Koopman Models*, `arXiv:2612.09023` (`Dynamical Systems / Numerical Analysis (math.DS; math.NA)`)
- **Contribution:** [#25000 — `contributions/2026-12-10_finite_koopman_ident/NOTE.md`](../contributions/2026-12-10_finite_koopman_ident/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27696` | **Verifier SHA-256:** `5b46c2291698ee18ce6d3f5e99b78b59fff2d4d0d74299da86dc5d0ecec7270b`
- **Verification:** **CLEAN PASS** — `python -W error verify_finite_koopman_ident.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FiniteKoopmanIdent.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q finite-Koopman suites confirming partition additivity of centered second moments summing to 1/12, Markov trace preservation, and invariant multiplicity witness
- Formalized 20 Init-only Lean 4.36.0 theorems including interval_second_moment_cleared, midpoint_variance_nonneg, and koopman_subspace_monotone (ALL_ZERO_BAD)
