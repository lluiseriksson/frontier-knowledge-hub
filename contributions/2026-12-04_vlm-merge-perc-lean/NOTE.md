# Tracing Perceptual Transfer in Vision-Language Models via Model Merging: Constructive Lean 4 Universal Linear Model-Merging Envelope proving convex merging `a * s1 + (W - a) * s2` (`a <= W`) stays inside `[W * min s1 s2, W * max s1 s2]`

- **Original Paper:** Jiashu Li, Tianyu Gao, Qinglong Liu, Jinping Wang, Zimin Xia, Maolin Wang, Ye Wei, Zhiqiang Gao, [arXiv:2612.05958](https://arxiv.org/abs/2612.05958)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2dbea0af02d749ca`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vlm_merge_perc.py`](src/verify_vlm_merge_perc.py), [`lean/VlmMergePerc.lean`](lean/VlmMergePerc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiashu Li, Tianyu Gao, Qinglong Liu, Jinping Wang, Zimin Xia, Maolin Wang, Ye Wei, Zhiqiang Gao ([arXiv:2612.05958](https://arxiv.org/abs/2612.05958), *Tracing Perceptual Transfer in Vision-Language Models via Model Merging*) study Tracing Perceptual Transfer in Vision-Language Models via Model Merging.

## Our Verified Contribution

1. **Universal Linear Model-Merging Envelope proving convex merging `a * s1 + (W - a) * s2` (`a <= W`) stays inside `[W * min s1 s2, W * max s1 s2]` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VLM Perceptual-Transfer Model-Merging Convex Interpolation Envelope) (Python `0/0/0`, `2dbea0af02d749ca`):** exact-Q/integer verification.
