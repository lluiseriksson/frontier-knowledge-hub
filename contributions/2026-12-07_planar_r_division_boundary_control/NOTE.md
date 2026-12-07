# Cycle #1365 — Planar $r$-Divisions with Boundary Control and Applications

- **Source:** [arXiv:2612.07619](https://arxiv.org/abs/2612.07619) (`math.CO` / `cs.CG`)
- **Authors:** Andrew Suk, Su Zhou
- **Scope:** Exact integer and `fractions.Fraction` verification of Theorem `thm:main` multicolor planar $r$-division budgets ($N/r + \sum |Q_i|/\rho_i$) on triangulated grids $G_{M,M}$, boundary counts $\le 4\sqrt{r}$, Euler girth crossing bounds (`thm:crossingintro`, `thm:girthcrossing`), and Pach–Sharir exponents (`thm:pachsharir`), plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_planar_r_division_boundary_control.py`](verify_planar_r_division_boundary_control.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`PlanarRDivisionBoundaryControl.lean`](lean/PlanarRDivisionBoundaryControl.lean)
