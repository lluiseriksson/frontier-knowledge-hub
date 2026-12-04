# Seeing Motion from the Right Perspective: Improving MLLMs with Question-Aligned Relative Trajectories for 4D Understanding: Constructive Lean 4 Universal 4D relative-velocity world-frame invariance proving shifting world origin by `w0` leaves relative observer-target velocity `((obj2+w0)-(obs2+w0)) - ((obj1+w0)-(obs1+w0))` identically equal to `(obj2-obs2) - (obj1-obs1)`

- **Original Paper:** Woojeong Jin, Ho-Deok Jang, Inwoong Lee, Taeoh Kim, Dongyoon Wee, Minho Shim, [arXiv:2612.04349](https://arxiv.org/abs/2612.04349)
- **Date (UTC):** 2026-12-04T02:34:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`95430ed0876e8481`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mllm_4d_rel_traj.py`](src/verify_mllm_4d_rel_traj.py), [`lean/Mllm4dRelTraj.lean`](lean/Mllm4dRelTraj.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Woojeong Jin, Ho-Deok Jang, Inwoong Lee, Taeoh Kim, Dongyoon Wee, Minho Shim ([arXiv:2612.04349](https://arxiv.org/abs/2612.04349), *Seeing Motion from the Right Perspective: Improving MLLMs with Question-Aligned Relative Trajectories for 4D Understanding*) study Seeing Motion from the Right Perspective: Improving MLLMs with Question-Aligned Relative Trajectories for 4D Understanding.

## Our Verified Contribution

1. **Universal 4D relative-velocity world-frame invariance proving shifting world origin by `w0` leaves relative observer-target velocity `((obj2+w0)-(obs2+w0)) - ((obj1+w0)-(obs1+w0))` identically equal to `(obj2-obs2) - (obj1-obs1)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Question-Aligned 4D Relative Trajectory World-Origin Invariance) (Python `0/0/0`, `95430ed0876e8481`):** exact-Q/integer verification.
