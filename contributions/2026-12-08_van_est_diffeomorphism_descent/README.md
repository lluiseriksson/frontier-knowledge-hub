# The van Est Isomorphism for Diffeomorphism Groups as Homotopy Descent (`arXiv:2612.10479`)

**Paper:** *The van Est isomorphism for diffeomorphism groups as homotopy descent* (Sam Nariman, arXiv:2612.10479).

## Verified Mathematical Content

1. **Chevalley-Eilenberg & Jet Lie Algebra Complexes:** Exact $\mathbb{Q}$ verification of Jacobi identities, $d_{\mathrm{CE}}^2 = 0$, and Betti numbers for $\mathfrak{sl}_2(\mathbb{Q})$ (`[1,0,0,1]`) and truncated formal vector-field jets $\mathfrak{L}_0(4)$.
2. **Koszul-Sullivan CDGA & Leray-Hirsch Cohomology of $B_{Y_2}$:** Exact $\mathbb{Q}$ RREF verification of $H^*(Y_2 \hcoker \mathrm{SU}(2); \mathbb{Q})$ (`H^1=H^3=0, \dim H^4=1, \dim H^5=2`) and $H^*(B_{Y_2}; \mathbb{Q})$ (`[1,0,1,0,1,2,1,2]`), confirming $e^4 = c_2^2 = 0$ and vanishing of continuous MMM classes $\kappa_i = 0$ for $i > 2$.
3. **Stable Continuous Betti Poincaré Series:** Exact algebraic equality between $\operatorname{Sym}(H^{>2}(B_{Y_2})[-2])$ (`[2,3,3,4,5,5]`) and $\frac{(1+t^3)^2(1+t^5)^2}{(1-t^2)(1-t^4)}$, verifying $b_3^{\mathrm{cts}} = 2$ ($g \ge 6$) and Kotschick-Morita $\kappa_2 \ne 0$ ($g \ge 7$, $d \le \lfloor(2g-2)/3\rfloor$).

## Verification Artifacts

- `verify_van_est_diffeomorphism_descent.py` — Pure-stdlib exact $\mathbb{Q}$ verifier (`python -W error`).
- `lean/VanEstDiffeomorphismDescent.lean` — 20 constructive `Init`-only Lean 4.36.0 theorems (`ALL_ZERO_BAD` axioms).
