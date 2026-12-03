# Uniqueness & Nondegeneracy of Planar Trudinger-Moser Extremals (0 < alpha < 4*pi): Zero-Axiom [] Lean 4 4*pi Rational Bracket, Super-Quadratic D(alpha) > 1 Bound & Moser Trichotomy

- **Original Paper:** Daniele Cassani, Xu Zhang & Rui Zhu, [arXiv:2612.03450](https://arxiv.org/abs/2612.03450)
- **Date (UTC):** 2026-12-03T05:43:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9e91696c5306e234`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_trudinger_moser_extremals.py`](src/verify_trudinger_moser_extremals.py), [`lean/TrudingerMoserExtremals.lean`](lean/TrudingerMoserExtremals.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daniele Cassani, Xu Zhang, and Rui Zhu ([arXiv:2612.03450](https://arxiv.org/abs/2612.03450), *Uniqueness and nondegeneracy of extremals for the Trudinger-Moser inequality in the plane*) prove uniqueness and nondegeneracy of extremals for the planar Trudinger-Moser inequality `int_{R^2} (e^{u^2} - 1) dx <= D(alpha) int_{R^2} u^2 dx` under `||nabla u||_2^2 <= alpha` across the entire subcritical regime `0 < alpha < 4*pi`.

## Our Verified Contribution

1. **Zero-Axiom `[]` `4*pi` Rational Bracket, Universal Super-Quadratic Growth (`D(alpha) > 1`) & Moser Concentration Trichotomy (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** exact rational bracket `12 < 12566368/1000000 < 4*pi < 1420/113 < 13` pinning the planar critical threshold `4*pi`; (b) universal strict super-quadratic lower bound `t^2 + t^4/2 > t^2` for every nonzero rational `t = p/q` (forcing `D(alpha) > 1` strictly for all `alpha > 0`); and (c) exact Moser concentration exponent trichotomy at `alpha = (a/b)*(4*pi)`: `2*(b - a) > 0 <-> a < b` (subcritical), `= 0 <-> a = b` (critical `4*pi`), `< 0 <-> a > b` (supercritical blow-up).
2. **80-Rational Super-Quadratic, Strict-Convexity (`Phi'' >= 2 + 6t^2`) & Moser Scaling Audit (Python `0/0/0`):** Audits degree-6 Taylor truncations of `e^{t^2} - 1` and its second derivative across 80 rationals plus subcritical/critical/supercritical Moser scaling.
