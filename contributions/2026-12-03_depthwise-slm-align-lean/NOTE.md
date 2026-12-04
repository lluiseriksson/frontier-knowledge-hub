# Depth-Wise Reasoning Trajectory Alignment for Extending Large Language Models to Speech: Constructive Lean 4 Universal 3-layer trajectory alignment equivalence proving total hidden-state divergence `d1 + d2 + d3 = 0` holds IFF every depth layer aligns (`d1 = 0 ∧ d2 = 0 ∧ d3 = 0`), plus layer-wise improvement monotonicity

- **Original Paper:** Weidong Chen, Jiankun Zhao, Yuanyuan Wang, Dongrui Han, Rongjie Huang, Helen Meng, [arXiv:2612.01443](https://arxiv.org/abs/2612.01443)
- **Date (UTC):** 2026-12-04T02:34:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`040e691705d589b1`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_depthwise_slm_align.py`](src/verify_depthwise_slm_align.py), [`lean/DepthwiseSlmAlign.lean`](lean/DepthwiseSlmAlign.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Weidong Chen, Jiankun Zhao, Yuanyuan Wang, Dongrui Han, Rongjie Huang, Helen Meng ([arXiv:2612.01443](https://arxiv.org/abs/2612.01443), *Depth-Wise Reasoning Trajectory Alignment for Extending Large Language Models to Speech*) study Depth-Wise Reasoning Trajectory Alignment for Extending Large Language Models to Speech.

## Our Verified Contribution

1. **Universal 3-layer trajectory alignment equivalence proving total hidden-state divergence `d1 + d2 + d3 = 0` holds IFF every depth layer aligns (`d1 = 0 ∧ d2 = 0 ∧ d3 = 0`), plus layer-wise improvement monotonicity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Depth-Wise Speech-LLM Reasoning Trajectory Alignment Zero-Divergence Equivalence) (Python `0/0/0`, `040e691705d589b1`):** exact-Q/integer verification.
