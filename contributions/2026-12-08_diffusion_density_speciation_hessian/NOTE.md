# Density Speciation Events in Diffusion Models: Hessian Critical Directions and Modal Leverage (`arXiv:2612.11618`)

- **Cycle:** `#1762` | **Contrib:** `#17933` | **Sweep:** `#19324`
- **Opportunity ID:** `OPP-2026-12-08-19354`
- **Domain:** `Probability, Machine Learning Theory & PDEs (stat.ML, cs.LG, math.PR)`
- **Python Verifier (`-W error`):** [`verify_diffusion_density_speciation_hessian.py`](./verify_diffusion_density_speciation_hessian.py) — `CHECKS=12`, `OVERALL: ALL PASS`, `CERT_SHA256=c28f4eb9a56b0588e1f154580b3a4e580f70552ac2e461de02a5381c5367b1ed`
- **Lean 4.36.0 Module:** [`lean/DiffusionDensitySpeciationHessian.lean`](./lean/DiffusionDensitySpeciationHessian.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Decomposes score and Hessian dynamics during generative diffusion speciation via Bayesian posterior covariance Cov_{gamma_t}(S_t^kappa) and Tweedie denoiser-covariance identities.

- Verified exact Bayesian mixture score S_t = sum gamma_k S_k, zero centered first moment sum gamma_k (S_k - S) = 0, and exact Hessian decomposition H_t = E[H_k] + Cov(S_k)
- Checked PSD modal-leverage quadratic forms and exact Tweedie covariance scaling Cov(S_k) = (alpha^2/sigma^4) Cov(m_k) on VP OU schedules (alpha^2 + sigma^2 = 1)
- Formalized 20 Init-only Lean 4.36.0 theorems for posterior score cancellation, covariance nonnegativity, Tweedie linearity, and variance symmetry (ALL_ZERO_BAD)
