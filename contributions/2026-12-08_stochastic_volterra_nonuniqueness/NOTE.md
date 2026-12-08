# When does pathwise uniqueness fail for stochastic Volterra equations? A kernel criterion and sharp Holder exponents (`arXiv:2612.11270`)

- **Cycle:** `#1873` | **Contrib:** `#18384` | **Sweep:** `#19880`
- **Opportunity ID:** `OPP-2026-12-08-19910`
- **Domain:** `Stochastic Analysis & Volterra Equations (math.PR)`
- **Python Verifier (`-W error`):** [`verify_stochastic_volterra_nonuniqueness.py`](./verify_stochastic_volterra_nonuniqueness.py) — `CHECKS=25`, `OVERALL: ALL PASS`, `CERT_SHA256=c3e02c1d1c550b628df5981c3d7a839cb9b8be9184fdda4e0e529e2abdd6602e`
- **Lean 4.36.0 Module:** [`lean/StochasticVolterraNonuniqueness.lean`](./lean/StochasticVolterraNonuniqueness.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves failure of pathwise uniqueness for singular Volterra kernels k(t)=t^{-alpha} (alpha in (0,1/2)) and Holder diffusion (x^+)^xi via scaling (c lam^{1-alpha}b, c^{1-xi} lam^{1/2-alpha} nu).

- Verified exact Q Volterra kernel L^2 boundary 1 - 2*alpha > 0, Brownian drift-noise exponent split 1/2, and self-similar exponent collapse c^xi = lam^{-1/2}
- Formalized 20 Init-only Lean 4.36.0 theorems for L^2 integrability threshold alpha < 1/2, drift-noise 1/2 gap, and self-similar scaling collapse identities (ALL_ZERO_BAD)
