# PathConFuzz: Constraint-Guided Fuzzing via Path Analysis for Web Applications: Constructive Lean 4 Universal Path-Coverage Progress Bound proving solving `nNew >= 1` additional path constraints (`nBase + nNew = nCov <= nTot`) strictly reduces uncovered web-application branches `nTot - nCov < nTot - nBase`

- **Original Paper:** Xiarun Chen, Jiaxing Xu, Chenhui Cui, Chunrong Fang, Wenjun Wu, Weiping Wen, Tao Li, Rubing Huang, Tsong Yueh Chen, [arXiv:2612.05131](https://arxiv.org/abs/2612.05131)
- **Date (UTC):** 2026-12-04T19:00:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`be5f02c1b8905ce7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pathconfuzz_web.py`](src/verify_pathconfuzz_web.py), [`lean/PathconfuzzWeb.lean`](lean/PathconfuzzWeb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiarun Chen, Jiaxing Xu, Chenhui Cui, Chunrong Fang, Wenjun Wu, Weiping Wen, Tao Li, Rubing Huang, Tsong Yueh Chen ([arXiv:2612.05131](https://arxiv.org/abs/2612.05131), *PathConFuzz: Constraint-Guided Fuzzing via Path Analysis for Web Applications*) study PathConFuzz: Constraint-Guided Fuzzing via Path Analysis for Web Applications.

## Our Verified Contribution

1. **Universal Path-Coverage Progress Bound proving solving `nNew >= 1` additional path constraints (`nBase + nNew = nCov <= nTot`) strictly reduces uncovered web-application branches `nTot - nCov < nTot - nBase` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PathConFuzz Constraint-Guided Web-Fuzzing Branch-Coverage Monotonicity) (Python `0/0/0`, `be5f02c1b8905ce7`):** exact-Q/integer verification.
