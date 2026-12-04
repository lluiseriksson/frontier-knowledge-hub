# HydraFlow: A Controlled Comparison of Guidance Mechanisms for 5'UTR Design: Constructive Lean 4 Universal naturalness-regularized selection equivalence proving sequence B beats sequence A under weight `lam` (`aA + lam*nA < aB + lam*nB`) IFF naturalness gain exceeds activity trade-off (`aA - aB < lam * (nB - nA)`)

- **Original Paper:** Jae-Won Lee, Sang-Heon Lee, Seungjin Choi, Hyunjin Shin, [arXiv:2612.03343](https://arxiv.org/abs/2612.03343)
- **Date (UTC):** 2026-12-04T02:34:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`df8c60331cccfee2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hydraflow_utr_pareto.py`](src/verify_hydraflow_utr_pareto.py), [`lean/HydraflowUtrPareto.lean`](lean/HydraflowUtrPareto.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jae-Won Lee, Sang-Heon Lee, Seungjin Choi, Hyunjin Shin ([arXiv:2612.03343](https://arxiv.org/abs/2612.03343), *HydraFlow: A Controlled Comparison of Guidance Mechanisms for 5'UTR Design*) study HydraFlow: A Controlled Comparison of Guidance Mechanisms for 5'UTR Design.

## Our Verified Contribution

1. **Universal naturalness-regularized selection equivalence proving sequence B beats sequence A under weight `lam` (`aA + lam*nA < aB + lam*nB`) IFF naturalness gain exceeds activity trade-off (`aA - aB < lam * (nB - nA)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HydraFlow 5'UTR Multi-Objective Activity-Naturalness Pareto Scalarization) (Python `0/0/0`, `df8c60331cccfee2`):** exact-Q/integer verification.
