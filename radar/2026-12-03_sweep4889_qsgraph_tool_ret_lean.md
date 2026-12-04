# Sweep #4889 — QS-Graph: Query-Shot Augmentation and Graph Hyperlink Expansion for Large-Scale Tool Retrieval: Constructive Lean 4 Universal Hyperlink-Expansion Coverage Gain proving adding `nExp >= 1` hyperlink-expanded tools to `nBase` query-shot candidates with `nBase + nExp = nAug <= nCat` strictly lifts recall `nBase < nAug ∧ nBase < nCat` (`arXiv:2612.04768`)

- **Date (UTC):** 2026-12-04T18:59:07Z
- **Original author(s):** Zhoucai Tang, Xiangpeng Li, Yuan Su, Deqiang Ouyang, Ning Wang ([arXiv:2612.04768](https://arxiv.org/abs/2612.04768))
- **Contribution:** `contributions/2026-12-04_qsgraph-tool-ret-lean` (#4743)
- **Verification:** Python `0/0/0` (`be184e25111bdc54`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Hyperlink-Expansion Coverage Gain proving adding `nExp >= 1` hyperlink-expanded tools to `nBase` query-shot candidates with `nBase + nExp = nAug <= nCat` strictly lifts recall `nBase < nAug ∧ nBase < nCat` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (QS-Graph Query-Shot and Hyperlink Expansion Retrieval Coverage Bound) (`0/0/0`):** exact arithmetic audit (`be184e25111bdc54`).
