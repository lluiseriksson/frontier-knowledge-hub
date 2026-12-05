# Cycle #464 — arXiv:2611.41521 (`Second moments and non-vanishing of Rankin--Selberg L-functions in the weight aspect`)

**Authors:** Hui Wang (HKU Shenzhen), Xin Wang (Tsinghua YMSC)
**Source:** [arXiv:2611.41521](https://arxiv.org/abs/2611.41521) (`twisted_second_moment_and_nonvanishing.tex`)

## Key Findings & Independent Verification

1. **Kim–Sarnak Spectral Exponents & Crossover $\delta = 79/87$ (Theorems 1–2, Prop. `v6:prop:joint-error`):**
   - Verified the full algebraic bridge from Kim–Sarnak $\theta = 7/64$ to $25/32 = 1 - 2\theta$, twist boundary $\rho_*(\delta) = \min(\delta - 1/3, 50/87) = 4\mathfrak{a}(\delta)$, power-saving exponent $\sigma(\delta,\rho) = \min\bigl(\frac{3\delta-1-3\rho}{2}, \frac{50-87\rho}{64}\bigr) > 0$, and crossover $\delta = 79/87$ across $67$ $\delta$-grid points.
   - Confirmed exact rational non-vanishing proportions $1 - (1 + \mathfrak{a}(\delta))^{-3}$ and $6$-digit decimal prefixes:
     - $\delta = 2/5$: $a = 1/60 \implies 10{,}981 / 226{,}981 \approx 0.048378$;
     - $\delta = 9/10$: $a = 17/120 \implies 843{,}353 / 2{,}571{,}353 \approx 0.327980$;
     - $\delta \in [79/87, 1]$: $a = 25/174 \implies 2{,}612{,}575 / 7{,}880{,}599 \approx 0.331519$;
     - First-order slope near $\delta = 1/3 + \varepsilon$: $3/4\,\varepsilon$.
2. **Variational Mollifier Optimization ($P_a(u)$, Eq. 3889–3910):**
   - Verified in exact `Fraction` polynomial calculus that $P_a(u) = \frac{3(a+1)u^2 - a u^3}{3+2a}$ satisfies $P_a(0)=P_a'(0)=0$, $P_a(1)=1$, $\mu_1^2 / \int_0^1 P_a''(u)^2\,du = \frac{a^2+3a+3}{3a^2}$, and achieves exact equality $\mu_1(P_a,a)^2/\mu_2(P_a,a) = 1 - (1+a)^{-3}$, dominating $25$ independent polynomial perturbation trials.
3. **Hecke Multiplicativity, Euler Products & $Q_Y(f) \ge 0$ Certificate (Lemma 2, Eq. 1134, Eq. 3976):**
   - Verified over $4$ exact rational Chebyshev Hecke eigenvalue families $\lambda_g(p^m) = U_m(t_p/2)$:
     - $100$ instances of Lemma `Euler product` identity (Eq. 641);
     - Exact degree-$10$ generating-series coefficient verification of Eq. (1134) across all $0 \le a, b \le 3$;
     - Exact partial-summation positivity certificate $Q_Y(f) \ge 0$ via Eq. (3973) & Eq. (3976) across primes $p \in \{2,3,5\}$ and cutoffs $J \in \{1..4\}$.
