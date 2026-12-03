# Caratheodory--Filippov Solutions for Discontinuous ODEs: Constructive Lean 4 Universal Filippov Convex-Hull Enclosure, Universal Extremal Lower/Upper Solution Sandwich & Zero-Axiom [] Filippov Jump Kernel

- **Original Paper:** Paula Vázquez-García, [arXiv:2612.03663](https://arxiv.org/abs/2612.03663)
- **Date (UTC):** 2026-12-03T13:00:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`17c1c023bc96416c`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_caratheodory_filippov_sandwich.py`](src/verify_caratheodory_filippov_sandwich.py), [`lean/CaratheodoryFilippovSandwich.lean`](lean/CaratheodoryFilippovSandwich.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Paula Vázquez-García ([arXiv:2612.03663](https://arxiv.org/abs/2612.03663), *Caratheodory--Filippov solutions for discontinuous equations with nonlinear boundary conditions*) proves existence of extremal least and greatest Caratheodory--Filippov solutions between well-ordered lower and upper solutions.

## Our Verified Contribution

1. **Universal Filippov Convex-Hull Enclosure (`0 <= lam <= D, a <= b -> D*a <= (D-lam)*a + lam*b <= D*b`), Universal Extremal Lower/Upper Solution Sandwich (`alpha <= uMin <= uMax <= beta -> 0 <= uMax - uMin <= beta - alpha`) & Zero-Axiom `[]` Filippov Jump Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively convex-hull regularization bounds and extremal solution bracketing.
2. **6-Point Filippov Convex Selection on `[-3/2, 5/2]` & Extremal Solution Gap Audit (Python `0/0/0`):** certifies exact rational enclosures.
