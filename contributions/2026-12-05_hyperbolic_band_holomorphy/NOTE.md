# Beyond K-Theory: Geometry and Holomorphy in Hyperbolic Band Theory (arXiv:2608.01596)

- **Author:** Steven Rayan, *Beyond K-Theory: Geometry and Holomorphy in Hyperbolic Band Theory*, arXiv:2608.01596 (`math-ph`, `cond-mat.mes-hall`, `math.AG`, `math.KT`).
- **Core Results:**
  1. **Topological $K$-Theory Collapse (`eq:intro-line-collapse`, `eq:intro-rank-collapse`):** For a closed hyperbolic surface $X = \mathbb{H}^2/\Gamma$ of genus $g \ge 2$, every abelian quasimomentum character $\chi \in \mathrm{Hom}(\Gamma, \mathrm{U}(1)) \cong \mathrm{Jac}(X)$ yields a degree-zero flat line bundle satisfying $[L_\chi] = [\mathcal{O}_X] \in K^0(X)$, and every rank-$r$ Narasimhan–Seshadri stable bundle $E_\rho$ (moving in moduli dimension $r^2(g-1)+1$) satisfies $[E_\rho] = r[\mathcal{O}_X] \in K^0(X)$, proving nonfactorization of spectral and geometric observables across fibrewise $K^0(X)$, $K^0(B)$, and operator $K$-theory.
  2. **Kotani–Sunada Hodge Hessian & Torelli Reconstruction (`Theorem thm:hodge-hessian`):** The lowest eigenvalue $\lambda_0(a)$ of $\Delta_a = (d+ia)^*(d+ia)$ satisfies
     $$\operatorname{Hess}_0(\lambda_0)(\alpha,\beta) = \frac{2}{\operatorname{Area}(X)}\int_X \alpha \wedge *\beta,$$
     recovering (with the integral intersection form) the principally polarized Jacobian and underlying conformal/hyperbolic surface modulo the Torelli group despite vanishing variation in $K^0(X)$.
  3. **Wilson Walk Expansions & Arithmetic Congruence Towers:** Closed-walk traces $\mathrm{Tr}(H_\rho^n) = \sum_{|w|=n} A_w \operatorname{tr}\rho(\gamma_w)$ depend nontrivially on character variety coordinates; along congruence covers $G_n$, logarithmic systole growth yields power-law convergence for analytic observables and $O((\log |G_n|)^{-s})$ rates for $C^s$ observables.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_hyperbolic_band_holomorphy.py`) checking Gauss-Bonnet area $4\pi(g-1)$ & Jacobian dimension $g$ / Narasimhan-Seshadri moduli dimension $r^2(g-1)+1$ vs. topological rank $K^0$-collapse, $2g \times 2g$ symplectic Riemann intersection form & Hodge-star $J^2 = -I$, and Fuchsian congruence systole/Wilson-trace scaling.
  - Axiom-free Lean 4.36.0 formalization (`HyperbolicBandHolomorphy.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
