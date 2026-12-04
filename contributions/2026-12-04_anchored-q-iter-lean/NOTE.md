# Model Completed Anchored Q Iteration: Value Iteration on a Learned Local Model for Input Constrained Control: Constructive Lean 4 Universal box-actuator feasibility identity proving every admissible control action `uMin <= u <= uMax` on `Int` has non-negative headroom to both saturation limits whose sum equals exact actuator span `(u - uMin) + (uMax - u) = uMax - uMin`

- **Original Paper:** Dhruv Singh Kushwaha, Zoleikha Abdollahi Biron, [arXiv:2612.00448](https://arxiv.org/abs/2612.00448)
- **Date (UTC):** 2026-12-04T07:17:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d4d3d462d9c98053`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_anchored_q_iter.py`](src/verify_anchored_q_iter.py), [`lean/AnchoredQIter.lean`](lean/AnchoredQIter.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dhruv Singh Kushwaha, Zoleikha Abdollahi Biron ([arXiv:2612.00448](https://arxiv.org/abs/2612.00448), *Model Completed Anchored Q Iteration: Value Iteration on a Learned Local Model for Input Constrained Control*) study Model Completed Anchored Q Iteration: Value Iteration on a Learned Local Model for Input Constrained Control.

## Our Verified Contribution

1. **Universal box-actuator feasibility identity proving every admissible control action `uMin <= u <= uMax` on `Int` has non-negative headroom to both saturation limits whose sum equals exact actuator span `(u - uMin) + (uMax - u) = uMax - uMin` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Anchored Q-Iteration Input-Constrained Control Box-Margin Identity) (Python `0/0/0`, `d4d3d462d9c98053`):** exact-Q/integer verification.
