# Sweep #18700 — Cauchy-Gauss-Bonnet Area Law & Exact Gamma Ratios for Hyperbolic Brownian Hulls (`arXiv:2612.09768`, Cycle #1583)

- **Date:** 2026-12-08
- **Paper:** *The expected area of the convex hull of hyperbolic Brownian motion*, `arXiv:2612.09768` (`Stochastic Geometry & Hyperbolic Probability (math.PR, math.DG)`)
- **Contribution:** [#17433 — `contributions/2026-12-08_hyperbolic_brownian_hull_area/NOTE.md`](../contributions/2026-12-08_hyperbolic_brownian_hull_area/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18730` | **Lemma ID:** `LEM-2026-12-08-333316942`
- **Verification:** **CLEAN PASS** — python -W error verify_hyperbolic_brownian_hull_area.py -> CHECKS=71/71, OVERALL: ALL PASS; lean -DwarningAsError=true HyperbolicBrownianHullArea.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `428f2b8cbcdf6a0b8309b090567a638f7d3726184ecdebb8bc0c69cc521effdd`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q[pi^+-1] Gamma-ratio evaluation of Corollary cor:exp across triangular rates lambda_k = k(k+1)/2 (k=1..14) confirming E Area(H_{T_1}) = pi^3/4 - 2*pi and (lambda/pi)*(E Per)^2 = E Area + 2*pi
Exact proof that 1 + 8*lambda_k = (2*k + 1)^2 rationalizes every triangular exponential-time hyperbolic Brownian hull moment into Pochhammer pi powers
Exact Klein-Poincare conformal differential ds identity dq/(1 - q^2) = 2*dz/(1 - z^2), hyperbolic m-gon Gauss-Bonnet defect, and -pi*t^2/32 curvature rescaling
