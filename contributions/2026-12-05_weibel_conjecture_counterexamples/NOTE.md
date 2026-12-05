# arXiv:2608.16066 — Some Explicit Counter-Examples to Weibel's Conjecture

- **Author:** Shane Kelly
- **Domain:** `math.KT` / `math.AG` / `math.AC` (Negative Algebraic $K$-Theory)
- **Theorem Count Added:** 20 (Standalone Lean 4.36.0, zero axioms beyond standard core)

## Main Result
Constructs explicit non-noetherian commutative rings $R$ of **Krull dimension $1$** whose spectrum $\mathrm{Spec}\, R$ has just **two points**, yet $K_{-d}(R) \cong \mathbb{Z} \neq 0$ for **all integers $d \ge 2$** (demonstrating that noetherianity in Kerz–Strunk–Tamme's resolution of Weibel's conjecture cannot be dropped without replacing Krull dimension by valuative dimension):
- **Method:** Glues a $K_{<0}$-contractible filtered colimit of regular schemes $R_\infty$ along an infinite-faced polyhedron converging topologically to $S^{d-1}$ so $S^d \simeq D^d/\partial D^d$ produces nontrivial Bass contractions in $K_{-d}$.
- **Sharpness at $d=1$:** Recalls why Krull dimension $0$ with $K_{-1}(R)\neq 0$ is impossible for commutative rings via nilinvariance, absolute flatness, Sabbagh coherence, and regular stable coherence.
