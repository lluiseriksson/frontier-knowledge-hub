# Short-Advice Reduction from Diffie-Hellman to Discrete Logarithm (`arXiv:2611.22290`)

**Paper:** *A Little Advice Suffices: Diffie-Hellman Is as Hard as Discrete Logarithm* (Yuwen Zhou, arXiv:2611.22290).

## Verified Mathematical Content

1. **Smooth Numbers in Short Intervals & Genus-2 Window (`thm:smooth`, `prop:goodcurve`):** Exact $\mathbb{Q}$ check of $K^*(\theta,\delta) = \frac{13 + 30\delta}{\delta(30\theta - 17)}$, giving $K^*(3/4, 1/8) = 268/11 < 25 = K_0$.
2. **Exact Genus-2 Hyperelliptic Curve Jacobians over $\mathbb{F}_p$:** Exact $\mathbb{F}_p$ and $\mathbb{F}_{p^2}$ point counts, Weil bound, and $L(1) = \#J_f(\mathbb{F}_p)$ inside $[p^2 - \frac{1}{2}p^{3/2}, p^2 + \frac{1}{2}p^{3/2}]$.
3. **Implicit Pohlig-Hellman & CRT Maurer Reduction (`lem:ph`, `thm:main`, `thm:char`):** Exact simulation recovering hidden exponents modulo $p$ via non-cyclic Sylow $q$-group queries and $30\lceil\log_2 p\rceil + 12$ advice bits.

## Verification Artifacts

- `verify_diffie_hellman_smooth_advice.py` — Pure-stdlib exact verifier (`python -W error`).
- `lean/DiffieHellmanSmoothAdvice.lean` — 20 constructive `Init`-only Lean 4.36.0 theorems (`ALL_ZERO_BAD` axioms).
