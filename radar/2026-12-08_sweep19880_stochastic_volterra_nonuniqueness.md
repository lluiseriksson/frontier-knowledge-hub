# Sweep #19880 — When does pathwise uniqueness fail for stochastic Volterra equations? A kernel criterion and sharp Holder exponents (`arXiv:2612.11270`, Cycle #1873)

- **Date:** 2026-12-08
- **Paper:** *When does pathwise uniqueness fail for stochastic Volterra equations? A kernel criterion and sharp Holder exponents*, `arXiv:2612.11270` (`Stochastic Analysis & Volterra Equations (math.PR)`)
- **Contribution:** [#18384 — `contributions/2026-12-08_stochastic_volterra_nonuniqueness/NOTE.md`](../contributions/2026-12-08_stochastic_volterra_nonuniqueness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19910` | **Verifier SHA-256:** `c3e02c1d1c550b628df5981c3d7a839cb9b8be9184fdda4e0e529e2abdd6602e`
- **Verification:** **CLEAN PASS** — `python -W error verify_stochastic_volterra_nonuniqueness.py` -> `CHECKS=25`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StochasticVolterraNonuniqueness.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Volterra kernel L^2 boundary 1 - 2*alpha > 0, Brownian drift-noise exponent split 1/2, and self-similar exponent collapse c^xi = lam^{-1/2}
- Formalized 20 Init-only Lean 4.36.0 theorems for L^2 integrability threshold alpha < 1/2, drift-noise 1/2 gap, and self-similar scaling collapse identities (ALL_ZERO_BAD)
