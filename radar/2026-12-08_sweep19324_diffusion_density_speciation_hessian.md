# Sweep #19324 — Density Speciation Events in Diffusion Models: Hessian Critical Directions and Modal Leverage (`arXiv:2612.11618`, Cycle #1762)

- **Date:** 2026-12-08
- **Paper:** *Density Speciation Events in Diffusion Models: Hessian Critical Directions and Modal Leverage*, `arXiv:2612.11618` (`Probability, Machine Learning Theory & PDEs (stat.ML, cs.LG, math.PR)`)
- **Contribution:** [#17933 — `contributions/2026-12-08_diffusion_density_speciation_hessian/NOTE.md`](../contributions/2026-12-08_diffusion_density_speciation_hessian/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19354` | **Verifier SHA-256:** `c28f4eb9a56b0588e1f154580b3a4e580f70552ac2e461de02a5381c5367b1ed`
- **Verification:** **CLEAN PASS** — `python -W error verify_diffusion_density_speciation_hessian.py` -> `CHECKS=12`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DiffusionDensitySpeciationHessian.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Bayesian mixture score S_t = sum gamma_k S_k, zero centered first moment sum gamma_k (S_k - S) = 0, and exact Hessian decomposition H_t = E[H_k] + Cov(S_k)
- Checked PSD modal-leverage quadratic forms and exact Tweedie covariance scaling Cov(S_k) = (alpha^2/sigma^4) Cov(m_k) on VP OU schedules (alpha^2 + sigma^2 = 1)
- Formalized 20 Init-only Lean 4.36.0 theorems for posterior score cancellation, covariance nonnegativity, Tweedie linearity, and variance symmetry (ALL_ZERO_BAD)
