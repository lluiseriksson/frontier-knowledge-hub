# Point2RBox++: Revisiting Point-Supervised Oriented Object Detection: Constructive Lean 4 Universal weak-supervision efficiency law proving labeling `1 <= N` objects by 2D center points (`2 * N`) strictly saves `3 * N` annotation parameters compared to 5-DOF rotated boxes (`2 * N < 5 * N ∧ 5 * N - 2 * N = 3 * N`)

- **Original Paper:** Xue Yang, Teng Zhang, Ziqian Fan, Mingxin Liu, Peiyuan Zhang, Fengxiang Wang, [arXiv:2612.02039](https://arxiv.org/abs/2612.02039)
- **Date (UTC):** 2026-12-04T09:44:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`00476541d4d652ff`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_point2rbox_pp.py`](src/verify_point2rbox_pp.py), [`lean/Point2rboxPp.lean`](lean/Point2rboxPp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xue Yang, Teng Zhang, Ziqian Fan, Mingxin Liu, Peiyuan Zhang, Fengxiang Wang ([arXiv:2612.02039](https://arxiv.org/abs/2612.02039), *Point2RBox++: Revisiting Point-Supervised Oriented Object Detection*) study Point2RBox++: Revisiting Point-Supervised Oriented Object Detection.

## Our Verified Contribution

1. **Universal weak-supervision efficiency law proving labeling `1 <= N` objects by 2D center points (`2 * N`) strictly saves `3 * N` annotation parameters compared to 5-DOF rotated boxes (`2 * N < 5 * N ∧ 5 * N - 2 * N = 3 * N`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Point2RBox++ Point-Supervised vs Oriented-Box Annotation-DOF Savings) (Python `0/0/0`, `00476541d4d652ff`):** exact-Q/integer verification.
