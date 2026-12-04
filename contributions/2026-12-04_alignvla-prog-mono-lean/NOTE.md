# AlignVLA: Action and Progress Alignment for Robust Vision-Language-Action Models: Constructive Lean 4 Universal progress-alignment telescoping proving ordered VLA progress milestones (`p0 <= p1`, `p1 <= p2`, `p2 <= p3`) sum stage increments exactly to net completion (`(p3 - p2) + (p2 - p1) + (p1 - p0) = p3 - p0`)

- **Original Paper:** JunLin Cui, Min Ren, Liuyu Xiang, Zhenbo Xu, Zhaofeng He, [arXiv:2612.01027](https://arxiv.org/abs/2612.01027)
- **Date (UTC):** 2026-12-04T12:05:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5358f5180ae42d25`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_alignvla_prog_mono.py`](src/verify_alignvla_prog_mono.py), [`lean/AlignvlaProgMono.lean`](lean/AlignvlaProgMono.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

JunLin Cui, Min Ren, Liuyu Xiang, Zhenbo Xu, Zhaofeng He ([arXiv:2612.01027](https://arxiv.org/abs/2612.01027), *AlignVLA: Action and Progress Alignment for Robust Vision-Language-Action Models*) study AlignVLA: Action and Progress Alignment for Robust Vision-Language-Action Models.

## Our Verified Contribution

1. **Universal progress-alignment telescoping proving ordered VLA progress milestones (`p0 <= p1`, `p1 <= p2`, `p2 <= p3`) sum stage increments exactly to net completion (`(p3 - p2) + (p2 - p1) + (p1 - p0) = p3 - p0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AlignVLA Monotonic Task-Progress Sub-Goal Additivity) (Python `0/0/0`, `5358f5180ae42d25`):** exact-Q/integer verification.
