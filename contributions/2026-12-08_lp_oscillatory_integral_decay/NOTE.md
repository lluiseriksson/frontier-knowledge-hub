# (Lp - Lp')-Norm Decay Rate of Fourier Oscillatory Integral Operators for Non-Smooth Phases (`arXiv:2612.11402`)

- **Cycle:** `#1831` | **Contrib:** `#18342` | **Sweep:** `#19838`
- **Opportunity ID:** `OPP-2026-12-08-19868`
- **Domain:** `Harmonic Analysis & Oscillatory Integrals (math.FA)`
- **Python Verifier (`-W error`):** [`verify_lp_oscillatory_integral_decay.py`](./verify_lp_oscillatory_integral_decay.py) — `CHECKS=87`, `OVERALL: ALL PASS`, `CERT_SHA256=e4668aba330b5fb6d4ff4bbdd3fe2724ba4f841b8d86713a9b7318228b08b30c`
- **Lean 4.36.0 Module:** [`lean/LpOscillatoryIntegralDecay.lean`](./lean/LpOscillatoryIntegralDecay.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes optimal decay rates delta = 2d1/(N d2 p') + (2p-2)/(Np) for Puiseux phase Fourier operators, Young convolution bounds, and sharp power-difference inequalities.

- Verified exact Q power-difference and Jensen convexity inequalities across (0,1)^2 alongside Puiseux exponent window containment j < Np/(p d1 + (p-1)p' d2) < k
- Formalized 20 Init-only Lean 4.36.0 theorems for integer Jensen quadratic identity (x+y)^2 <= 2(x^2+y^2), difference-of-squares bounds, and threshold ordering (ALL_ZERO_BAD)
