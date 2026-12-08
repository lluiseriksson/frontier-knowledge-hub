# Projected Stochastic Gradient Langevin Dynamics for Constrained Sampling (`arXiv:2612.11298`)

- **Cycle:** `#1876` | **Contrib:** `#18387` | **Domain:** `stat.ML` (Statistical Machine Learning & MCMC Sampling)
- **Paper:** *Projected Stochastic Gradient Langevin Dynamics for Constrained Sampling on Non-convex Domains*, `arXiv:2612.11298`
- **Python Verifier:** [`verify_projected_sgld_nonconvex_sampling.py`](./verify_projected_sgld_nonconvex_sampling.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/ProjectedSgldNonconvexSampling.lean`](./lean/ProjectedSgldNonconvexSampling.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Contracted Non-Convex Mixing (`Thm. W2contraction`, `Thm. main`):** Using Neumann spectral gap $\lambda > 0$, continuous projected Langevin semigroups contract $W_2(\mu P_t, \nu P_t) \le A_2 e^{-\lambda t} W_2(\mu, \nu)$, and step-size perturbed kernels $Q_{\eta, b}^m$ ($m = \lceil \tau/\eta \rceil$) contract by $\frac{1}{2}$ up to discretization floor $\Delta_{\eta,b}$:
   $$W_2(\mu Q_{\eta,b}^m, \pi) \le \frac{1}{2} W_2(\mu, \pi) + \Delta_{\eta,b}.$$
2. **Projection Step Error Envelope (`Thm. projection`):** Discrete Euler-projection drift satisfies $W_1(\nu Q_\eta^N, \nu P_T) \le C_E(1 + T)\sqrt{\eta}(1 - \log\eta)$ for $\eta \in (0, 1/2]$ and $T = N\eta$.
3. **Doeblin Total-Variation Geometric Mixing (`Prop. invariant`):** Unique invariant measure $\pi_{\eta, b}$ mixes at rate $(1 - \alpha_\eta)^N$ with TV error decaying geometrically along powers $k = 1, 2, \dots$ and explicit asymptotic fixed-point ball $2\Delta_{\eta, b}$.
