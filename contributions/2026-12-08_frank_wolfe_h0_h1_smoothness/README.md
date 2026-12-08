# Frank–Wolfe Method under Generalized $(H_0, H_1)$-Smoothness (`arXiv:2612.11433`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of local $(H_0, H_1)$-smooth descent quadratic upper bounds, step-size trust-radius guarantees $H_1\|x^{k+1}-x^k\|^2 \le \frac{\gamma}{2} \le \frac{1}{2} < 1$, and Levitin–Polyak strong-convexity residuals (arXiv:2612.11433):

- Exact $\mathbb{Q}$ verification of quadratic $(H_0, H_1)$ upper bounds, $\gamma$-quasar-convex termination gap $f(x^k) - f^* \le \Delta/\gamma$, and one-step trust-radius halving.

## Files
- `verify_frank_wolfe_h0_h1_smoothness.py` — pure-stdlib zero-float generalized-smooth Frank–Wolfe verifier.
- `lean/FrankWolfeH0H1Smoothness.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
