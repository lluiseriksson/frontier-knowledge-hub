# Sweep #5258 — VeilPRBench: Can Code Review Agents Catch Vulnerabilities in Pull Requests That Resolve Real Issues?: Constructive Lean 4 Universal PR-Security Audit Conservation proving vulnerable pull requests `nVuln` split into flagged catches `nCatch` and missed vulnerabilities `nMiss` (`nCatch + nMiss = nVuln`) enforce `nCatch <= nVuln ∧ nVuln - nCatch = nMiss` (`arXiv:2612.05271`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Xinhao Song, Xiaofei Yin, Yuxuan Xiao, Ji He, Lijun Li, Yan Teng, Gongshen Liu, Huijia Zhu, Jie Li ([arXiv:2612.05271](https://arxiv.org/abs/2612.05271))
- **Contribution:** `contributions/2026-12-04_veilprbench-sec-lean` (#5094)
- **Verification:** Python `0/0/0` (`d79db5e8f090cf58`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal PR-Security Audit Conservation proving vulnerable pull requests `nVuln` split into flagged catches `nCatch` and missed vulnerabilities `nMiss` (`nCatch + nMiss = nVuln`) enforce `nCatch <= nVuln ∧ nVuln - nCatch = nMiss` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (VeilPRBench Code-Review Agent Vulnerability-Detection Recall Conservation) (`0/0/0`):** exact arithmetic audit (`d79db5e8f090cf58`).
