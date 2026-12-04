# LLM-Assisted Exploration of Equally Good Concept Bottleneck Models: Constructive Lean 4 Universal Rashomon-equivalence criterion proving two candidate Concept Bottleneck Models with accuracies `a1, a2 : Int` inside symmetric tolerance `-eps <= a1 - a2 <= eps` achieve identical accuracy (`a1 = a2`) IFF their signed performance gap vanishes

- **Original Paper:** Haosen Shi, Sichao Li, Sai Ma, Chudi Zhong, [arXiv:2612.03059](https://arxiv.org/abs/2612.03059)
- **Date (UTC):** 2026-12-04T04:51:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`902734fe71f158d1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_llm_cbm_rashom.py`](src/verify_llm_cbm_rashom.py), [`lean/LlmCbmRashom.lean`](lean/LlmCbmRashom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haosen Shi, Sichao Li, Sai Ma, Chudi Zhong ([arXiv:2612.03059](https://arxiv.org/abs/2612.03059), *LLM-Assisted Exploration of Equally Good Concept Bottleneck Models*) study LLM-Assisted Exploration of Equally Good Concept Bottleneck Models.

## Our Verified Contribution

1. **Universal Rashomon-equivalence criterion proving two candidate Concept Bottleneck Models with accuracies `a1, a2 : Int` inside symmetric tolerance `-eps <= a1 - a2 <= eps` achieve identical accuracy (`a1 = a2`) IFF their signed performance gap vanishes (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Concept Bottleneck Rashomon-Set Zero-Gap Equivalence) (Python `0/0/0`, `902734fe71f158d1`):** exact-Q/integer verification.
