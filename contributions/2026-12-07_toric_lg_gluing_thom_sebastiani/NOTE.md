# Cycle #1382 — Thom–Sebastiani Sums and Gluing of Toric Landau–Ginzburg Models

- **Source:** [arXiv:2612.07607](https://arxiv.org/abs/2612.07607) (`math.AG`)
- **Author:** Victor Ibrahim Santos El Adji
- **Scope:** Exact rational (`fractions.Fraction`) and integer verification of all 5 smooth toric del Pezzo Hori–Vafa potentials ($\mathbf{P}^2, \mathbf{P}^1\times\mathbf{P}^1, \mathrm{Bl}_{1..3}\mathbf{P}^2$), all $15$ glued 3D Laurent potentials $\phi_{ij,\kappa}$ via toric quotient slicing (`prop:toric-quotient`), polar duality, quantum period constant terms $c_2, c_3, c_4$, and Lagrange multiplier opposite-sign identity (`thm:gluing-general`), plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_toric_lg_gluing_thom_sebastiani.py`](verify_toric_lg_gluing_thom_sebastiani.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`ToricLgGluingThomSebastiani.lean`](lean/ToricLgGluingThomSebastiani.lean)
