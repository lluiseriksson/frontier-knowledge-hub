# QS-Graph: Query-Shot Augmentation and Graph Hyperlink Expansion for Large-Scale Tool Retrieval: Constructive Lean 4 Universal Hyperlink-Expansion Coverage Gain proving adding `nExp >= 1` hyperlink-expanded tools to `nBase` query-shot candidates with `nBase + nExp = nAug <= nCat` strictly lifts recall `nBase < nAug ∧ nBase < nCat`

- **Original Paper:** Zhoucai Tang, Xiangpeng Li, Yuan Su, Deqiang Ouyang, Ning Wang, [arXiv:2612.04768](https://arxiv.org/abs/2612.04768)
- **Date (UTC):** 2026-12-04T18:59:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`be184e25111bdc54`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qsgraph_tool_ret.py`](src/verify_qsgraph_tool_ret.py), [`lean/QsgraphToolRet.lean`](lean/QsgraphToolRet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhoucai Tang, Xiangpeng Li, Yuan Su, Deqiang Ouyang, Ning Wang ([arXiv:2612.04768](https://arxiv.org/abs/2612.04768), *QS-Graph: Query-Shot Augmentation and Graph Hyperlink Expansion for Large-Scale Tool Retrieval*) study QS-Graph: Query-Shot Augmentation and Graph Hyperlink Expansion for Large-Scale Tool Retrieval.

## Our Verified Contribution

1. **Universal Hyperlink-Expansion Coverage Gain proving adding `nExp >= 1` hyperlink-expanded tools to `nBase` query-shot candidates with `nBase + nExp = nAug <= nCat` strictly lifts recall `nBase < nAug ∧ nBase < nCat` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (QS-Graph Query-Shot and Hyperlink Expansion Retrieval Coverage Bound) (Python `0/0/0`, `be184e25111bdc54`):** exact-Q/integer verification.
