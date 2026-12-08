# Sweep #19838 — (Lp - Lp')-Norm Decay Rate of Fourier Oscillatory Integral Operators for Non-Smooth Phases (`arXiv:2612.11402`, Cycle #1831)

- **Date:** 2026-12-08
- **Paper:** *(Lp - Lp')-Norm Decay Rate of Fourier Oscillatory Integral Operators for Non-Smooth Phases*, `arXiv:2612.11402` (`Harmonic Analysis & Oscillatory Integrals (math.FA)`)
- **Contribution:** [#18342 — `contributions/2026-12-08_lp_oscillatory_integral_decay/NOTE.md`](../contributions/2026-12-08_lp_oscillatory_integral_decay/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19868` | **Verifier SHA-256:** `e4668aba330b5fb6d4ff4bbdd3fe2724ba4f841b8d86713a9b7318228b08b30c`
- **Verification:** **CLEAN PASS** — `python -W error verify_lp_oscillatory_integral_decay.py` -> `CHECKS=87`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LpOscillatoryIntegralDecay.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q power-difference and Jensen convexity inequalities across (0,1)^2 alongside Puiseux exponent window containment j < Np/(p d1 + (p-1)p' d2) < k
- Formalized 20 Init-only Lean 4.36.0 theorems for integer Jensen quadratic identity (x+y)^2 <= 2(x^2+y^2), difference-of-squares bounds, and threshold ordering (ALL_ZERO_BAD)
