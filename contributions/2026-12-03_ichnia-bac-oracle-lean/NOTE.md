# Ichnia: Semantic Effect Oracles for Black-Box Broken Access Control Detection: Constructive Lean 4 ALL 3/3 Zero-Axiom [] Universal Semantic-Postcondition BAC Soundness & Response-Blind Insufficiency Proof

- **Original Paper:** Ruozhao Yang, Jiongchi Yu, Yuqiang Sun, Junjie Wang, Xiaofei Xie, [arXiv:2612.03182](https://arxiv.org/abs/2612.03182)
- **Date (UTC):** 2026-12-03T17:03:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`17641741278060b7`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**)
- **Files:** [`src/verify_ichnia_bac_oracle.py`](src/verify_ichnia_bac_oracle.py), [`lean/IchniaBacOracle.lean`](lean/IchniaBacOracle.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruozhao Yang, Jiongchi Yu, Yuqiang Sun, Junjie Wang, Xiaofei Xie ([arXiv:2612.03182](https://arxiv.org/abs/2612.03182), *Ichnia: Semantic Effect Oracles for Black-Box Broken Access Control Detection*) infer operation postconditions to detect 103 black-box broken access control vulnerabilities (31 zero-days, 18 new CVEs) across 20 web apps.

## Our Verified Contribution

1. **ALL 3/3 Zero-Axiom [] Universal Semantic-Postcondition BAC Soundness & Response-Blind Insufficiency Proof (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact Differential State-Effect Oracle & CVE Audit (Python `0/0/0`, `17641741278060b7`):** exact-Q/integer verification.
