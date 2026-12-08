# Optimal Last-Iterate Rates for Proximal Point Methods

- **Source:** [arXiv:2612.11644](https://arxiv.org/abs/2612.11644)
- **Pack ID:** `2026-12-08_last_iterate_proximal_constant_stepsize` (Cycle `#1757`)
- **Lean Module:** `LastIterateProximalConstantStepsize` (`20` constructive `Init`-only theorems, `0` `sorry`/`omega`/`simp`)

## Exact Results Verified
- Exact rational check of the population proximal displacement inequality $(1/(2\lfloor k/2\rfloor) + 2/k)/(k - \lfloor k/2\rfloor) \le 9/k^2$ for all $k \ge 2$.
- Dyadic lag-interval contraction bound $3\sqrt{KK'}/(K-K') \le 1/2$ across $128 \le K/K' \le 512$ and exact $10^4 \to 5$ lag schedule.
- Explicit rational verification of $\|z_k - z_0\| \le 3r$, step length $\le 3r/k$, and slope $\le 3r/(k\eta)$ along proximal trajectories.
