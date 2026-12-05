# Dynamics of Bubble Coalescence under Asymmetric Boundary Constraints by Wall and Capillary: Constructive Lean 4 Universal Incompressible Coalescence Dominance proving positive parent bubble volumes (`1 <= v1`, `1 <= v2`) strictly lie below merged volume `max v1 v2 < v1 + v2` with exact second-bubble recovery

- **Original Paper:** Jiahua Li, Tao Wang, Mengqi Ye, Hanli Bi, Tianyou Wang, Zhizhao Che, [arXiv:2612.04391](https://arxiv.org/abs/2612.04391)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`76fd119cf54d0af4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bubble_coal_asym.py`](src/verify_bubble_coal_asym.py), [`lean/BubbleCoalAsym.lean`](lean/BubbleCoalAsym.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiahua Li, Tao Wang, Mengqi Ye, Hanli Bi, Tianyou Wang, Zhizhao Che ([arXiv:2612.04391](https://arxiv.org/abs/2612.04391), *Dynamics of Bubble Coalescence under Asymmetric Boundary Constraints by Wall and Capillary*) study Dynamics of Bubble Coalescence under Asymmetric Boundary Constraints by Wall and Capillary.

## Our Verified Contribution

1. **Universal Incompressible Coalescence Dominance proving positive parent bubble volumes (`1 <= v1`, `1 <= v2`) strictly lie below merged volume `max v1 v2 < v1 + v2` with exact second-bubble recovery (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Asymmetric-Boundary Bubble-Coalescence Volume-Conservation Law) (Python `0/0/0`, `76fd119cf54d0af4`):** exact-Q/integer verification.
