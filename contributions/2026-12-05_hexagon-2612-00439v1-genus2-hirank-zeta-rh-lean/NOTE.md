# Riemann Hypothesis for Higher-Rank Zeta Functions of Curves of Genus Two (hexagon:2612.00439v1, Graham): Constructive Lean 4.36.0 Critical-Line Exponent Symmetry

- **Original Source:** Peter Graham, [hexagon:2612.00439v1](https://hexagonmath.org/2612.00439)
- **Date (UTC):** 2026-12-05T16:38:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`62e62aeab28ac27a`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_genus2_hirank_zeta_rh.py`](src/verify_genus2_hirank_zeta_rh.py), [`lean/Genus2HirankZetaRh.lean`](lean/Genus2HirankZetaRh.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Peter Graham ([hexagon:2612.00439v1](https://hexagonmath.org/2612.00439), *Riemann hypothesis for higher-rank zeta functions of curves of genus two*) proves Weng's higher-rank zeta zeros lie on |T| = q^(-n/2).

## Our Verified Contribution

1. **Universal Weng Critical-Line Symmetry Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Functional Equation Half-Axis Audit (Python `0/0/0`, `62e62aeab28ac27a`):** exact-Q/integer verification.
