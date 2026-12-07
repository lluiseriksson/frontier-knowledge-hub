# Cycle #1390 — How Far Is a Complex From Admitting a Perfect Discrete Morse Function?

- **Source:** [arXiv:2612.07313](https://arxiv.org/abs/2612.07313) (`math.AT` / `cs.CG`)
- **Authors:** Bartosz Furmanek, Jakub Mazur, Manuel Soriano-Trigueros
- **Scope:** Exact rational (`fractions.Fraction`) verification of Lefschetz complexes $(X, \dim, \kappa)$, algebraic discrete Morse elementary cancellation (`def:cancellation`: $\kappa'(x,y) = \kappa(x,y) - \kappa(s,t)^{-1}\kappa(s,y)\kappa(x,t)$), $\partial'^2 = 0$ and exact homology Betti-number invariance across arbitrary cancellation orders (`thm:morse-complex`), shallow-pair layers (`proc:layers`) on the hollow tetrahedron $S^2$ (height $1$), closed edge/path complexes, and multi-layer non-perfect filtrations (`def:terminal`), plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_discrete_morse_height_lefschetz.py`](verify_discrete_morse_height_lefschetz.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`DiscreteMorseHeightLefschetz.lean`](lean/DiscreteMorseHeightLefschetz.lean)
