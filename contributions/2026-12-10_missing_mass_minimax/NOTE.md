# Minimax Missing-Mass Estimation Beyond Uniformity (`arXiv:2612.09184`)

- **Cycle:** `#3050` | **Contrib:** `#24565` | **Sweep:** `#27286`
- **Opportunity ID:** `OPP-2026-12-10-27191`
- **Domain:** `Statistics Theory & Information Theory (math.ST; cs.IT)`
- **Python Verifier (`-W error`):** [`verify_missing_mass.py`](./verify_missing_mass.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=293765834ed10df6be0f7144512b2b4e7585d66e001779074d4d64c9ea5d3a5a`
- **Lean 4.36.0 Module:** [`MissingMassMinimax.lean`](./MissingMassMinimax.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies conditional covariance Schur complement nonnegativity Cov(a,a) - Cov(a,X)^2/Var(X) >= 0 eq:condition-cov, Pythagorean variance bands V_h + (1-w)^2*(Q - V_h) eq:variance-bands, and critical convex interpolation eq:critical.

- Verified 3 exact-Q statistical suites covering residual Schur variance bounds, orthogonal variance-band minimization at w=1, and critical scale interpolation
- Formalized 20 Init-only Lean 4.36.0 theorems including schur_cov_two_cs, variance_band_min_at_one, and critical_interp_between (ALL_ZERO_BAD)
