# Test-Time Self-Supervised Learning for Motion Diffusion from Occluded Videos: Constructive Lean 4 Universal occlusion-supervision partition proving that in a `T`-frame video with `o < T` occluded frames, strictly positive unoccluded frames `1 <= T - o` remain available for test-time self-supervision

- **Original Paper:** Zihao Wu, Bohan Zeng, Kuo Wang, Yifan Dai, Yuran Wang, Daili Hua, [arXiv:2612.03722](https://arxiv.org/abs/2612.03722)
- **Date (UTC):** 2026-12-04T04:50:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c5fab48df52b64b1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_occl_mot_diff_ttt.py`](src/verify_occl_mot_diff_ttt.py), [`lean/OcclMotDiffTtt.lean`](lean/OcclMotDiffTtt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zihao Wu, Bohan Zeng, Kuo Wang, Yifan Dai, Yuran Wang, Daili Hua ([arXiv:2612.03722](https://arxiv.org/abs/2612.03722), *Test-Time Self-Supervised Learning for Motion Diffusion from Occluded Videos*) study Test-Time Self-Supervised Learning for Motion Diffusion from Occluded Videos.

## Our Verified Contribution

1. **Universal occlusion-supervision partition proving that in a `T`-frame video with `o < T` occluded frames, strictly positive unoccluded frames `1 <= T - o` remain available for test-time self-supervision (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Occluded-Video Motion Diffusion TTT Visible-Frame Supervision Partition) (Python `0/0/0`, `c5fab48df52b64b1`):** exact-Q/integer verification.
