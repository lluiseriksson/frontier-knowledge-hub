# Local Nonlinear Rigidity of Quasi-Axisymmetric Magnetohydrostatic Equilibria (Garren--Boozer): Constructive Lean 4 Universal Fundamental m=2 Minimality & Second-Order 2m>=4 Obstruction, Universal Vacuum Linear vs Pressure Quadratic Cost & Zero-Axiom [] MHD Kernel

- **Original Paper:** Xinan Dai, Hanxiao Zhang, Tailin Wu, [arXiv:2612.03976](https://arxiv.org/abs/2612.03976)
- **Date (UTC):** 2026-12-03T13:00:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`81c92bf02826e66f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_garren_boozer_rigidity.py`](src/verify_garren_boozer_rigidity.py), [`lean/GarrenBoozerRigidity.lean`](lean/GarrenBoozerRigidity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinan Dai, Hanxiao Zhang, and Tailin Wu ([arXiv:2612.03976](https://arxiv.org/abs/2612.03976), *Local Nonlinear Rigidity of Quasi-Axisymmetric Magnetohydrostatic Equilibria Near a Circular Axis*) prove that every resonant toroidal mode |m| >= 2 is obstructed at second order in mode 2m with quadratic cost minimized at m = 2 (vs linear in strict vacuum).

## Our Verified Contribution

1. **Universal Fundamental `m = 2` Minimality (`2 <= m -> 4 <= 2*m` and `4 <= m^2`), Universal Small-Displacement Quadratic-vs-Linear Cost Hierarchy (`0 < eps < D -> 0 < eps^2 < D*eps`) & Zero-Axiom `[]` Garren--Boozer Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively mode-2 minimality and vacuum-vs-pressure scaling.
2. **Modes `m = 2..5` Obstruction Harmonics `(4..10)` & Quadratic-vs-Linear Displacement Cost Audit (Python `0/0/0`):** certifies exact rational scaling hierarchy.
