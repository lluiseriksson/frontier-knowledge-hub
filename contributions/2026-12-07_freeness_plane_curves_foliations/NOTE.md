# Cycle #1372 — Freeness of Plane Curves and Singular Schemes of Foliations

- **Source:** [arXiv:2612.07904](https://arxiv.org/abs/2612.07904) (`math.AG`)
- **Authors:** Aline Vilela Andrade, Arturo Fernández-Pérez
- **Scope:** Exact algebraic and symbolic $\mathbb{Q}[x, y, z]$ (`fractions.Fraction`) verification of Theorem `thm:dPW` (du Plessis–Wall global Tjurina bounds), Proposition `prop:global-tau`, Corollary `bound_tiju` (`eq:tauformula`), and explicit Jacobian syzygy shifts $X' = X - \frac{g}{d}E \in \mathrm{Syz}(J_f)$ (`lem:syz`) on line arrangements $xyz(x^k - y^k)$ and cuspidal cubics, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction` & $\mathbb{Q}[x,y,z]$): [`verify_freeness_plane_curves_foliations.py`](verify_freeness_plane_curves_foliations.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`FreenessPlaneCurvesFoliations.lean`](lean/FreenessPlaneCurvesFoliations.lean)
