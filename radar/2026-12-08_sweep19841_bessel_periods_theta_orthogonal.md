# Sweep #19841 — Bessel Periods and Theta Correspondence for Orthogonal Groups (`arXiv:2612.11392`, Cycle #1834)

- **Date:** 2026-12-08
- **Paper:** *Bessel Periods and Theta Correspondence for Orthogonal Groups*, `arXiv:2612.11392` (`Automorphic Forms & Langlands Program (math.NT, math.RT)`)
- **Contribution:** [#18345 — `contributions/2026-12-08_bessel_periods_theta_orthogonal/NOTE.md`](../contributions/2026-12-08_bessel_periods_theta_orthogonal/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19871` | **Verifier SHA-256:** `1daed483a4980e9b345be2f078369917bc800985bbd980c5d0abf1807ee1ccf4`
- **Verification:** **CLEAN PASS** — `python -W error verify_bessel_periods_theta_orthogonal.py` -> `CHECKS=75`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BesselPeriodsThetaOrthogonal.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact arithmetic parity-center equivalence s=1 (eps=0) vs s=1/2 (eps=1), dual symplectic ranks Sp_{2n-4}, dimension conservation (2n-4)+3 = 2n-1, and vanishing indices
- Formalized 20 Init-only Lean 4.36.0 theorems for dual symplectic rank evenness, Bessel-index monotonicity, and orthogonal-symplectic dimension conservation (ALL_ZERO_BAD)
