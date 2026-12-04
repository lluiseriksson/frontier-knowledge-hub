# Controlled Attribution for Selective Visual Reinspection in Multimodal LLMs: Constructive Lean 4 Universal selective-reinspection savings bound proving revisiting a focused subset of visual tokens (`kRe < kAll`) strictly lowers cumulative attention work across `1 <= L` decoder layers (`L * kRe < L * kAll`)

- **Original Paper:** Chenghao Yue, Yu Luo, Yuanlong Zhang, [arXiv:2612.02370](https://arxiv.org/abs/2612.02370)
- **Date (UTC):** 2026-12-04T09:44:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f569730d6f7c1d19`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mllm_vis_reinspect.py`](src/verify_mllm_vis_reinspect.py), [`lean/MllmVisReinspect.lean`](lean/MllmVisReinspect.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chenghao Yue, Yu Luo, Yuanlong Zhang ([arXiv:2612.02370](https://arxiv.org/abs/2612.02370), *Controlled Attribution for Selective Visual Reinspection in Multimodal LLMs*) study Controlled Attribution for Selective Visual Reinspection in Multimodal LLMs.

## Our Verified Contribution

1. **Universal selective-reinspection savings bound proving revisiting a focused subset of visual tokens (`kRe < kAll`) strictly lowers cumulative attention work across `1 <= L` decoder layers (`L * kRe < L * kAll`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Controlled-Attribution Selective Visual-Reinspection Token-Budget Dominance) (Python `0/0/0`, `f569730d6f7c1d19`):** exact-Q/integer verification.
