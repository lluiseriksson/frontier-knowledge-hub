# Sweep #5091 — PathConFuzz: Constraint-Guided Fuzzing via Path Analysis for Web Applications: Constructive Lean 4 Universal Path-Coverage Progress Bound proving solving `nNew >= 1` additional path constraints (`nBase + nNew = nCov <= nTot`) strictly reduces uncovered web-application branches `nTot - nCov < nTot - nBase` (`arXiv:2612.05131`)

- **Date (UTC):** 2026-12-04T19:00:18Z
- **Original author(s):** Xiarun Chen, Jiaxing Xu, Chenhui Cui, Chunrong Fang, Wenjun Wu, Weiping Wen, Tao Li, Rubing Huang, Tsong Yueh Chen ([arXiv:2612.05131](https://arxiv.org/abs/2612.05131))
- **Contribution:** `contributions/2026-12-04_pathconfuzz-web-lean` (#4945)
- **Verification:** Python `0/0/0` (`be5f02c1b8905ce7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Path-Coverage Progress Bound proving solving `nNew >= 1` additional path constraints (`nBase + nNew = nCov <= nTot`) strictly reduces uncovered web-application branches `nTot - nCov < nTot - nBase` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (PathConFuzz Constraint-Guided Web-Fuzzing Branch-Coverage Monotonicity) (`0/0/0`):** exact arithmetic audit (`be5f02c1b8905ce7`).
