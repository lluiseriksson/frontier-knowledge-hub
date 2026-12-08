# Sweep #19305 — Quasilinear Wave Speed Monotonicity, Exact Endpoint Lifting & PINN Consistency (`arXiv:2612.08037`, Cycle #1743)

- **Date:** 2026-12-08
- **Paper:** *Numerical Approximation of Quasilinear Hyperbolic Problems: A Comparison of PINNs and HHT-alpha Finite Element Methods*, `arXiv:2612.08037` (`Numerical PDEs, Scientific Machine Learning & Hyperbolic Equations (math.NA, cs.LG)`)
- **Contribution:** [#17914 — `contributions/2026-12-08_quasilinear_hyperbolic_pinn_wave_speed/NOTE.md`](../contributions/2026-12-08_quasilinear_hyperbolic_pinn_wave_speed/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19335` | **Lemma ID:** `LEM-2026-12-08-333317102`
- **Verification:** **CLEAN PASS** — python -W error verify_quasilinear_hyperbolic_pinn_wave_speed.py -> CHECKS=22/22, OVERALL: ALL PASS; lean -DwarningAsError=true QuasilinearHyperbolicPinnWaveSpeed.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `a22e91b35656b18e3c8929c28fceb7bb9f5c549003286c871d208c1e470ce6b8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified Lemma lem:pinn-bc exact Dirichlet lifting satisfaction at x=a,b alongside constitutive monotonicity sigma(eps)^2 and tangent wave speed growth near |eps| -> 1/beta
Verified admissibility safety margin penalty L_adm and Theorem collocation consistency forcing every residual and initial loss term identically to zero under positive weights
Formalized boundary bubble endpoint zeros, constitutive monotonicity denominator bounds, sonic wave-speed cubic growth, and positive-weight loss decomposition across 20 Lean 4.36.0 theorems
