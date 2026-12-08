# On Minimal Projections of Seifert Surfaces (`arXiv:2612.10656`)

- **Paper:** *On minimal projections of Seifert surfaces* — Sebastian Baader, Jasmin Jörg, Josefina Villar (`math.GT`).
- **Core results verified:**
  1. **Smooth $4$-genus lower bound (`Theorem 1`, `Corollary 1`):** Every regular Seifert surface projection $\Sigma \subset \mathbb R^3$ with boundary knot $K = \partial \Sigma$ satisfies $c(\Sigma) \ge 2 g_s(K)$, with equality $c(\Sigma) = 2 g(\Sigma) = 2 g_s(K) = 1 + \ell - n$ for canonical fibre surfaces of positive $n$-strand staircase braid knots.
  2. **Jones polynomial degree bound & diagram surface upper bound (`Theorem 2`, `Corollary 2`, `Proposition 1`):** For any $k$-component boundary link $L = \partial \Sigma$, $c(\Sigma) \ge \lceil \deg V_L(t)/2 - (k-1)/4 \rceil$; for positive alternating knots, $\frac{1}{2}(c(K)+g(K)) \le c(\Sigma) \le \frac{1}{2}(c(K)+2g(K)-1)$; for general diagrams $D$ with $s^{\pm}(D)$ oriented Seifert circles, $c(\Sigma) \le c(D) - \max\{s^+, s^-\} + 1$.
  3. **Concrete knot invariants & Jones polynomials (`Section 1` & `Section 3`):** Exact Laurent polynomial verification for $3_1$, $5_1$, $6_2$, and $7_2$, confirming the 4-genus separation $2 g_s(6_2) = 2 < c(\Sigma) = 3 < 2 g(6_2) = 4$ vs $\deg V_{6_2} = 5$.
- **Artifacts:**
  - Exact rational & Laurent-polynomial verifier: [verify_seifert_surface_crossing_number.py](./verify_seifert_surface_crossing_number.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [SeifertSurfaceCrossingNumber.lean](./lean/SeifertSurfaceCrossingNumber.lean)
