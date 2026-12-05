# SS-BGD: A Sphere Sieve Batch Gradient Descent Algorithm for Selective-Labels Models: Constructive Lean 4 Universal Selective-Labels Sample Split proving `1 <= nAcc < nApp` approved applications with observed outcomes leave strictly positive unobserved rejected cases `1 <= nApp - nAcc ∧ nApp - nAcc < nApp` obeying `nAcc + (nApp - nAcc) = nApp`.

- **Original Paper:** Shakeeb Khan Elie Tamer Qingsong Yao, [arXiv:2612.06149](https://arxiv.org/abs/2612.06149)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`61a507c8f30b9753`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ssbgd_sel_lab.py`](src/verify_ssbgd_sel_lab.py), [`lean/SsbgdSelLab.lean`](lean/SsbgdSelLab.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shakeeb Khan Elie Tamer Qingsong Yao ([arXiv:2612.06149](https://arxiv.org/abs/2612.06149), *SS-BGD: A Sphere Sieve Batch Gradient Descent Algorithm for Selective-Labels Models*) study SS-BGD: A Sphere Sieve Batch Gradient Descent Algorithm for Selective-Labels Models.

## Our Verified Contribution

1. **Universal Selective-Labels Sample Split proving `1 <= nAcc < nApp` approved applications with observed outcomes leave strictly positive unobserved rejected cases `1 <= nApp - nAcc ∧ nApp - nAcc < nApp` obeying `nAcc + (nApp - nAcc) = nApp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Selective-Labels Econometric Cohort Labeled-vs-Unobserved Partition) (Python `0/0/0`, `61a507c8f30b9753`):** exact-Q/integer verification.
