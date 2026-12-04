# Seeing Objects Is Not Enough: Mitigating Relation Hallucinations in Vision-Language Models: Constructive Lean 4 Universal Relation-Triple Grounding Conservation proving reducing hallucinated `(subject, relation, object)` triples `h2 <= h1` under fixed predicted count `v1 + h1 = nTot` and `v2 + h2 = nTot` monotonically lifts grounded relation recall `v1 <= v2`

- **Original Paper:** Pengfei Wu, Dazhao Du, Zile Wang, Xiaoyi Pang, Jingcai Guo, Jie Zhang, Song Guo, [arXiv:2612.05017](https://arxiv.org/abs/2612.05017)
- **Date (UTC):** 2026-12-04T18:59:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`47e0c6c82968c22f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vlm_rel_halluc.py`](src/verify_vlm_rel_halluc.py), [`lean/VlmRelHalluc.lean`](lean/VlmRelHalluc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pengfei Wu, Dazhao Du, Zile Wang, Xiaoyi Pang, Jingcai Guo, Jie Zhang, Song Guo ([arXiv:2612.05017](https://arxiv.org/abs/2612.05017), *Seeing Objects Is Not Enough: Mitigating Relation Hallucinations in Vision-Language Models*) study Seeing Objects Is Not Enough: Mitigating Relation Hallucinations in Vision-Language Models.

## Our Verified Contribution

1. **Universal Relation-Triple Grounding Conservation proving reducing hallucinated `(subject, relation, object)` triples `h2 <= h1` under fixed predicted count `v1 + h1 = nTot` and `v2 + h2 = nTot` monotonically lifts grounded relation recall `v1 <= v2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Vision-Language Model Relation-Hallucination Triple Conservation) (Python `0/0/0`, `47e0c6c82968c22f`):** exact-Q/integer verification.
