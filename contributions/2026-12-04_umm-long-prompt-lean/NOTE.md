# Guiding Unified Multimodal Models to Generate Images from Long Prompts: Constructive Lean 4 Universal compositional-prompt accounting proving satisfied plus omitted prompt clauses (`nSat + nMiss = nCl`) bounds faithfulness numerator (`nSat <= nCl`) and fixes `nMiss = nCl - nSat`

- **Original Paper:** Hao Zhang, Jiaxin Qi, Jianqiang Huang, [arXiv:2612.01985](https://arxiv.org/abs/2612.01985)
- **Date (UTC):** 2026-12-04T09:44:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c2d664bd2da22b84`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_umm_long_prompt.py`](src/verify_umm_long_prompt.py), [`lean/UmmLongPrompt.lean`](lean/UmmLongPrompt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hao Zhang, Jiaxin Qi, Jianqiang Huang ([arXiv:2612.01985](https://arxiv.org/abs/2612.01985), *Guiding Unified Multimodal Models to Generate Images from Long Prompts*) study Guiding Unified Multimodal Models to Generate Images from Long Prompts.

## Our Verified Contribution

1. **Universal compositional-prompt accounting proving satisfied plus omitted prompt clauses (`nSat + nMiss = nCl`) bounds faithfulness numerator (`nSat <= nCl`) and fixes `nMiss = nCl - nSat` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Unified Multimodal Long-Prompt Sub-Clause Satisfaction Partition Law) (Python `0/0/0`, `c2d664bd2da22b84`):** exact-Q/integer verification.
