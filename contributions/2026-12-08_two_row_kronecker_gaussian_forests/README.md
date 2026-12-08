# Two-Row Kronecker Coefficients via Gaussian Forests

- **Source:** [arXiv:2612.11653](https://arxiv.org/abs/2612.11653)
- **Pack ID:** `2026-12-08_two_row_kronecker_gaussian_forests` (Cycle `#1754`)
- **Lean Module:** `TwoRowKroneckerGaussianForests` (`20` constructive `Init`-only theorems, `0` `sorry`/`omega`/`simp`)

## Exact Results Verified
- Exact two-variable Pieri expansion $h_a(1,q) h_b(1,q) = \sum_{z=0}^{\min(a,b)} q^z h_{a+b-2z}(1,q)$ across $0 \le a,b \le 5$.
- Direct agreement between the ballot-path label count ($H_0=0$, $H_i = H_{i-1} + d_i - 2z_i$, $H_t = n - 2k$) and $[q^k](1 - q) F(q) \ge 0$ centered at $n/2$.
- Exact symmetric unimodality of Gaussian binomial coefficients $\binom{n}{k}_q$ via $q$-Pascal recurrence and $S_4$ check $g((2,2),(2,2),(4-k,k)) = (1,0,1)$.
