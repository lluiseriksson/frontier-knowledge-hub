# Cycle #1386 — Euler Lie Algebras of Section Rings and Their Hom Twists

- **Source:** [arXiv:2612.07513](https://arxiv.org/abs/2612.07513) (`math.AG`)
- **Author:** Geoffrey Mboya
- **Scope:** Exact rational (`fractions.Fraction`) and integer verification of the Euler Lie algebra $W(R) = R E_R$ bracket `[f E_R, h E_R] = (deg h - deg f) f h E_R`, Lie antisymmetry and Jacobi identity on graded polynomial and weighted section rings, equal-degree recovery `(fh)k = f(hk)` (`thm:intrinsic-euler`), Veronese embedding bracket preservation $f E_R \mapsto d^{-1}\varphi(f) E_S$ (`thm:embeddings`), Hom-Lie Jacobi twist identity (`thm:homlie`), and the Hilbert-matched complete intersections $\mathbb{C}[x,y]/(x^2,y^3)$ vs $\mathbb{C}[x,y]/(xy, x^3+y^3)$ with Hilbert series $(1,2,2,1)$ and quadratic kernel ranks $1$ vs $2$, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_euler_lie_algebras_section_rings.py`](verify_euler_lie_algebras_section_rings.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`EulerLieAlgebrasSectionRings.lean`](lean/EulerLieAlgebrasSectionRings.lean)
