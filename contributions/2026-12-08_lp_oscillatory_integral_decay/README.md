# $(L^p-L^{p'})$-Norm Decay Rate of Fourier Oscillatory Integral Operators (`arXiv:2612.11402`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Puiseux phase operator bounds $\delta = \frac{2d_1}{Nd_2 p'} + \frac{2p-2}{Np}$, Young convolution exponents, and convexity/power-difference inequalities (arXiv:2612.11402):

- Exact $\mathbb{Q}$ verification of all three elementary power inequalities (`arit-ineq`) $|x-y|^m \le |x^m - y^m|$, $2((x+y)/2)^m \le x^m + y^m \le (x+y)^m$, and two-sided $2^{\pm m}$ bounds across $x, y \in (0,1)$, plus conjugate Hölder/Young triples.

## Files
- `verify_lp_oscillatory_integral_decay.py` — pure-stdlib zero-float oscillatory decay & inequality verifier.
- `lean/LpOscillatoryIntegralDecay.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
