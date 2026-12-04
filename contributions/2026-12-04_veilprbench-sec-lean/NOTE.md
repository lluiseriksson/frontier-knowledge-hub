# VeilPRBench: Can Code Review Agents Catch Vulnerabilities in Pull Requests That Resolve Real Issues?: Constructive Lean 4 Universal PR-Security Audit Conservation proving vulnerable pull requests `nVuln` split into flagged catches `nCatch` and missed vulnerabilities `nMiss` (`nCatch + nMiss = nVuln`) enforce `nCatch <= nVuln ∧ nVuln - nCatch = nMiss`

- **Original Paper:** Xinhao Song, Xiaofei Yin, Yuxuan Xiao, Ji He, Lijun Li, Yan Teng, Gongshen Liu, Huijia Zhu, Jie Li, [arXiv:2612.05271](https://arxiv.org/abs/2612.05271)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d79db5e8f090cf58`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_veilprbench_sec.py`](src/verify_veilprbench_sec.py), [`lean/VeilprbenchSec.lean`](lean/VeilprbenchSec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinhao Song, Xiaofei Yin, Yuxuan Xiao, Ji He, Lijun Li, Yan Teng, Gongshen Liu, Huijia Zhu, Jie Li ([arXiv:2612.05271](https://arxiv.org/abs/2612.05271), *VeilPRBench: Can Code Review Agents Catch Vulnerabilities in Pull Requests That Resolve Real Issues?*) study VeilPRBench: Can Code Review Agents Catch Vulnerabilities in Pull Requests That Resolve Real Issues?.

## Our Verified Contribution

1. **Universal PR-Security Audit Conservation proving vulnerable pull requests `nVuln` split into flagged catches `nCatch` and missed vulnerabilities `nMiss` (`nCatch + nMiss = nVuln`) enforce `nCatch <= nVuln ∧ nVuln - nCatch = nMiss` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VeilPRBench Code-Review Agent Vulnerability-Detection Recall Conservation) (Python `0/0/0`, `d79db5e8f090cf58`):** exact-Q/integer verification.
