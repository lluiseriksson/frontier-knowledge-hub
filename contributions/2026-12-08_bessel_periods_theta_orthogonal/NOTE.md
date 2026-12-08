# Bessel Periods and Theta Correspondence for Orthogonal Groups (`arXiv:2612.11392`)

- **Cycle:** `#1834` | **Contrib:** `#18345` | **Sweep:** `#19841`
- **Opportunity ID:** `OPP-2026-12-08-19871`
- **Domain:** `Automorphic Forms & Langlands Program (math.NT, math.RT)`
- **Python Verifier (`-W error`):** [`verify_bessel_periods_theta_orthogonal.py`](./verify_bessel_periods_theta_orthogonal.py) — `CHECKS=75`, `OVERALL: ALL PASS`, `CERT_SHA256=1daed483a4980e9b345be2f078369917bc800985bbd980c5d0abf1807ee1ccf4`
- **Lean 4.36.0 Module:** [`lean/BesselPeriodsThetaOrthogonal.lean`](./lean/BesselPeriodsThetaOrthogonal.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes global Bessel-theta lifts across parity eps in {0,1} via L-function poles at s=1 or nonvanishing at s=1/2, first occurrence in {n-1, n-2}, and vanishing for k < t-1.

- Verified exact arithmetic parity-center equivalence s=1 (eps=0) vs s=1/2 (eps=1), dual symplectic ranks Sp_{2n-4}, dimension conservation (2n-4)+3 = 2n-1, and vanishing indices
- Formalized 20 Init-only Lean 4.36.0 theorems for dual symplectic rank evenness, Bessel-index monotonicity, and orthogonal-symplectic dimension conservation (ALL_ZERO_BAD)
