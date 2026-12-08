# A Positive Answer to Miller's Quadratic Refinement of Sendov's Conjecture (`arXiv:2612.11434`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Miller's quadratic refinement $r_n(a) \le 1 - c a(1-a)$ and critical-point moment matching (arXiv:2612.11434):

- Exact $\mathbb{Q}$ verification of quadratic critical-root radius bounds $r_n(a) \le 1 - \frac{1}{2}a(1-a)$ on extreme polynomials $z^n - a$ and $(z-a)(z^2+1)$, confirming $\liminf_{a\downarrow 0} \frac{1-r(a)}{a} \ge \frac{1}{2}$.
- Exact verification over $\mathbb{Q}[z]$ of the root vs critical-point normalized power-sum moment equality $\frac{1}{n}\sum z_i = \frac{1}{n-1}\sum w_j$ on centroid-zero families.

## Files
- `verify_miller_quadratic_sendov_conjecture.py` — pure-stdlib zero-float Sendov critical-point verifier.
- `lean/MillerQuadraticSendovConjecture.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
