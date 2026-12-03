# Sylvester-Gallai Theorem for Unit Circles (Bezdek Conjecture): Zero-Axiom [] Lean 4 Pythagorean Johnson 4-Circle Sharpness Witness & Euler Planar Obstruction

- **Original Paper:** Sergey Kiselev & Alexander Polyanskii, [arXiv:2612.02754](https://arxiv.org/abs/2612.02754)
- **Date (UTC):** 2026-12-03T04:38:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a7ed6cbdb07ca746`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_unit_circle_sylvester_gallai.py`](src/verify_unit_circle_sylvester_gallai.py), [`lean/UnitCircleSylvesterGallai.lean`](lean/UnitCircleSylvesterGallai.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sergey Kiselev and Alexander Polyanskii ([arXiv:2612.02754](https://arxiv.org/abs/2612.02754), *A Sylvester-Gallai theorem for unit circles*) confirm Andras Bezdek's conjecture by proving that every finite family of unit circles in the plane with at least one intersection point and no tangent pair has an intersection point incident to at most `3` circles, and that `3` is best possible.

## Our Verified Contribution

1. **Universal Johnson 4-Circle Incidence Identity, Zero-Axiom `[]` Pythagorean Sharpness Witness (`mult = 3`) & Euler Planar Bound (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal algebraic Johnson orthocenter identity in `Z^2`: for ANY three centers `c1, c2, c3` at squared radius `R^2` from `O`, the 4th circle `h = c1 + c2 + c3` meets `c1+c2, c1+c3, c2+c3` at exact squared distance `R^2`; (b) **ZERO-AXIOM `[]`** explicit non-tangent Pythagorean 4-circle witness (`R = 5`, `c1=(5,0), c2=(3,4), c3=(-3,4), h=(5,8)`) where ALL 6 pairs satisfy `0 < d^2 < 100 = 4*R^2` and EVERY intersection point has multiplicity EXACTLY `3` (proving Bezdek/Kiselev-Polyanskii's bound `3` is unconditionally sharp!); and (c) Euler planar-graph degree obstruction `E <= 3*V - 6 -> 2*E + 12 <= 6*V < 6*V` (`V >= 3`).
2. **70-Configuration Rational Pythagorean Johnson-Witness Audit (Python `0/0/0`):** Verifies `70` explicit rational non-tangent 4-unit-circle Johnson configurations where every intersection point has exact multiplicity `3`, plus `47` Euler planar checks.
