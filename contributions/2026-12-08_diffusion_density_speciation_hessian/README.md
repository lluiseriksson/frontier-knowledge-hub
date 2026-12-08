# Density Speciation Events in Diffusion Models: Hessian Critical Directions

- **Source:** [arXiv:2612.11618](https://arxiv.org/abs/2612.11618)
- **Pack ID:** `2026-12-08_diffusion_density_speciation_hessian` (Cycle `#1762`)
- **Lean Module:** `DiffusionDensitySpeciationHessian` (`20` constructive `Init`-only theorems, `0` `sorry`/`omega`/`simp`)

## Exact Results Verified
- Exact Bayesian posterior mixture score $S_t = \sum_\kappa \gamma_t^\kappa S_t^\kappa$, zero centered first moment, and Hessian law-of-total-variance decomposition $H_t = \sum_\kappa \gamma_t^\kappa H_t^\kappa + \mathrm{Cov}_{\gamma_t}(S_t^\kappa)$.
- PSD modal-leverage quadratic forms along critical directions in variance-preserving OU schedules ($\alpha^2 + \sigma^2 = 1$).
- Exact Tweedie score–covariance bridge $\mathrm{Cov}_{\gamma_t}(S_t^\kappa) = (\alpha_t^2/\sigma_t^4)\mathrm{Cov}_{\gamma_t}(m_t^\kappa)$.
