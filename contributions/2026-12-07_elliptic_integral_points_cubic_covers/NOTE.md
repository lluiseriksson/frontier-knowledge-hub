# arXiv:2612.06352 (`math.NT`) — On the Arithmetic of Integral Points on Elliptic Curves

- **Title:** On the arithmetic of integral points on elliptic curves
- **Author:** Camille Amoyal
- **arXiv ID:** `2612.06352`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Cubic Genus-Two Covers & Chevalley–Weil Descent (`sec:strategy`):** Studying cubic covers of elliptic curves with a rational $2$-torsion point by smooth projective genus-$2$ curves ramified above $0_E$, explicit Chevalley–Weil descent decomposes $S$-integral points $\mathcal{U}(\mathcal{O}_{K,S})$ into finitely many twists ${}^\chi \Pi({}^\chi \mathcal{V}(\mathcal{O}_{K,S}))$ indexed by $\theta_{\Pi, S}$.
2. **Uniform Mordell–Lang Specialization (`th:UML`):** Embedding $i: C \hookrightarrow J = \operatorname{Jac}(C)$ yields canonical principal polarization intersection degree $\deg_{\mathcal{L}}(X) = \frac{(\Theta^g)}{(g-1)!} = g$ with no positive-dimensional cosets when $g \ge 2$, producing uniform bounds $\#C(K) \le c(g)^{1 + \operatorname{rk}\operatorname{Jac}(C)(K)}$.
3. **Dichotomy Toward Lang and Schmidt Conjectures:** Combining Landau–Siegel class-number / prime-divisor bounds with the twist rank estimates yields that for any fixed $\epsilon > 0$, every elliptic curve over $K$ satisfies at least one of Lang's or Schmidt's integral-point bounds, and Schmidt's conjecture holds unconditionally whenever $E(K)$ has a non-trivial $K$-rational torsion point.

## Verification Artifacts
- Exact Python verifier: `verify_elliptic_integral_points_cubic_covers.py` (pure stdlib `Fraction`/integer verification of short Weierstrass discriminant $\Delta_{(A,B)} = -16(4A^3+27B^2)$, Legendre curve $y^2=x(x-1)(x-\lambda)$ discriminant & $2$-torsion check, Poincaré intersection degree $(\Theta^g)/(g-1)! = g$, and exact integral point search on small elliptic curves).
- Formal Lean 4.36.0 module: `lean/EllipticIntegralPointsCovers.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).
