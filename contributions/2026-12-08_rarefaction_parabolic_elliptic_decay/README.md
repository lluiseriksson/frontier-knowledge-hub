# Global Stability of Rarefaction Waves for a Parabolic-Elliptic System (`arXiv:2612.11250`)

- **Cycle:** `#1884` | **Contrib:** `#18395` | **Domain:** `math.AP` (Nonlinear PDEs & Fractional Diffusion)
- **Paper:** *Global stability of the rarefaction waves for a parabolic-elliptic system*, `arXiv:2612.11250`
- **Python Verifier:** [`verify_rarefaction_parabolic_elliptic_decay.py`](./verify_rarefaction_parabolic_elliptic_decay.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/RarefactionParabolicEllipticDecay.lean`](./lean/RarefactionParabolicEllipticDecay.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Fractional Parabolic--Elliptic $L^q(\mathbb{R}^n)$ Decay (`Thm. 1`):** For fractional dissipation order $\alpha \in (1, 2]$ and initial data $u_0 \in L^1(\mathbb{R}^n) \cap L^\infty(\mathbb{R}^n)$, unique smooth global solutions satisfy
   $$\|u(t, \cdot)\|_{L^q(\mathbb{R}^n)} \le \frac{C}{(1 + t)^{\frac{n}{\alpha}\left(1 - \frac{1}{q}\right)}} \|u_0\|_{L^1 \cap L^\infty}, \qquad 1 \le q \le \infty.$$
2. **Sharp $L^1$--$L^\infty$ Endpoint Exponents:** At $q = 1$, decay exponent equals $0$ (conservation of total mass); at $q = \infty$, supremum norm decays at fractional heat rate $(1 + t)^{-n/\alpha}$ with strict monotonicity $\beta(\alpha, q_1) < \beta(\alpha, q_2)$ whenever $1 \le q_1 < q_2 \le \infty$.
3. **$L^p$--Interpolation & Scaling Verification:** Exact rational verification of Riesz--Thorin log-convex exponent interpolation $(1 - 1/q) = \theta (1 - 1/r)$ across rational $q, \alpha, n$ tuples and $t \mapsto (1+t)^{-n/\alpha}$ upper brackets.
