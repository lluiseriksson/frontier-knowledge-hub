# Cycle #2125 — Linear Bandit Support Function & Polynomial Uniform Approximation (`arXiv:2612.11476`)

- **Paper:** Amirhossein Meisami, *Optimal-Value Estimation in Linear Bandits: Geometry, Randomization, and Adaptivity*, [`arXiv:2612.11476`](https://arxiv.org/abs/2612.11476) (`cs.LG`, `stat.ML`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_linear_bandit_support_function.py`](./verify_linear_bandit_support_function.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/LinearBanditSupportFunction.lean`](./lean/LinearBanditSupportFunction.lean)

## Verified Core Results
1. **Convex Support Function Identities (`main.tex`):** Exact rational checks on $h_{\mathcal{X}}(\theta) = \max_{x \in \mathcal{X}} \langle x, \theta \rangle$, confirming positive homogeneity $h(c\theta) = c h(\theta)$ ($c \ge 0$), subadditivity $h(\theta_1 + \theta_2) \le h(\theta_1) + h(\theta_2)$, and cube equivalence $h_{[-1,1]^d}(\theta) = \|\theta\|_1$.
2. **Chebyshev Quadratic Proxy Error (`main.tex`):** Exact equioscillation check on quadratic approximation $||u| - (\frac18 + u^2)| \le \frac18$ on $[-1, 1]$.
