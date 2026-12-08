# Finite-Time Lyapunov Exponent Laws for SPDEs near Hopf Bifurcations in Truncated Wasserstein Distance (Cycle #1488)

- **Source paper:** `arXiv:2612.07717` (*Convergence of the laws of finite-time Lyapunov exponents for stochastic partial differential equations in truncated Wasserstein distances*, Alexandra Blessing Neamţu, Dirk Blömker)
- **Verification suite:** [verify_spde_ftle_truncated_wasserstein.py](verify_spde_ftle_truncated_wasserstein.py) (exact `fractions.Fraction` log-moment closure, truncated metric concavity, Swift–Hohenberg sign split, zero float, SHA-256 certificate)
- **Lean 4.36.0 formalization:** [SpdeFtleTruncatedWasserstein.lean](lean/SpdeFtleTruncatedWasserstein.lean) (20 constructive `Init`-only theorems, 0 sorry, 0 classical/quotient axioms)

## Mathematical Summary

For dissipative SPDEs $\partial_t u = \mathcal{A} u + \nu \mathcal{L} u + B(u,u) + F(u) + \sigma \partial_t W$ on separable Hilbert spaces in the multiscale regime $\nu = \sigma = \mathcal{O}(\varepsilon^2)$, $u(t) = \varepsilon U(\varepsilon^2 t)$:

1. **Logarithmic Moment Closure & Truncated Wasserstein Bridge (`Lemma ordnung`, `Lemma lem:truncWlogMom`):**
   Using $(1+x)(1+y) = (1 + xy) + (x+y) \ge 1 + xy$ for $x, y \ge 0$, the logarithmic class $\mathcal{O}_{\log}(1)$ ($\mathbb{E}\ln(1 + |M_\varepsilon|) \le C$) is closed under products and sums. Moreover, concavity of $\ln$ implies for every $\delta \in (0, 1)$ and $x > 0$:
   $$x \wedge 1 \le \frac{\ln(1 + x/\delta)}{\ln(1 + 1/\delta)},$$
   upgrading slow-time scale $\mathcal{W}_q(\mu^U, \mu^a) \le C_{q,\kappa} \varepsilon^{1-\kappa}$ invariant-measure approximations into explicit $\mathcal{W}_{\mathrm{tr}}(\mathrm{Law}(\lambda_T^U), \mathrm{Law}(\lambda_T^a)) \le C_T / \log(1/\varepsilon)$ rates for stationary finite-time Lyapunov exponents (FTLEs) even with un-signed quadratic terms $B(u,u)$.

2. **Swift–Hohenberg Hopf Bifurcation Sign Dichotomy (`thm:swift-hohenberg-ftle`):**
   Despite negative asymptotic top Lyapunov exponents caused by additive noise synchronization, stationary finite-time exponents sharply distinguish the Hopf threshold:
   - Subcritical ($\nu < 0$): $\lambda_T^U \le \nu < 0$ almost surely (pure contraction);
   - Supercritical ($\nu > 0$): $\liminf_{\varepsilon \downarrow 0} \mathbb{P}(\lambda_T^U > 0) \ge \mathbb{P}(\lambda_T^a > 0) > 0$, quantitatively separating expansion probabilities from amplitude normal-form approximations.
