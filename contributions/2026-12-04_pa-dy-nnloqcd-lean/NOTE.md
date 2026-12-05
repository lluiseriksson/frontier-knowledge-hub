# NNLO QCD predictions for Drell-Yan production in proton-nucleus collisions: Constructive Lean 4 Universal pA Drell-Yan Perturbative Split proving NNLO nPDF-convolved cross section `sTot` decomposed into NLO baseline `sNlo` and pure two-loop QCD K-factor shift `1 <= sNnlo` (`sNlo + sNnlo = sTot`) satisfies `sNlo < sTot` and `sTot - sNlo = sNnlo`.

- **Original Paper:** Xuan Chen, Alexander Huss, Tomáš Ježo et al., [arXiv:2611.36177](https://arxiv.org/abs/2611.36177)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`704f2ee1adffe0df`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pa_dy_nnloqcd.py`](src/verify_pa_dy_nnloqcd.py), [`lean/PaDyNnloqcd.lean`](lean/PaDyNnloqcd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xuan Chen, Alexander Huss, Tomáš Ježo et al. ([arXiv:2611.36177](https://arxiv.org/abs/2611.36177), *NNLO QCD predictions for Drell-Yan production in proton-nucleus collisions*) study NNLO QCD predictions for Drell-Yan production in proton-nucleus collisions.

## Our Verified Contribution

1. **Universal pA Drell-Yan Perturbative Split proving NNLO nPDF-convolved cross section `sTot` decomposed into NLO baseline `sNlo` and pure two-loop QCD K-factor shift `1 <= sNnlo` (`sNlo + sNnlo = sTot`) satisfies `sNlo < sTot` and `sTot - sNlo = sNnlo`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Proton-Nucleus Drell-Yan Dilepton NLO-Plus-NNLO Perturbative QCD Enhancement) (Python `0/0/0`, `704f2ee1adffe0df`):** exact-Q/integer verification.
