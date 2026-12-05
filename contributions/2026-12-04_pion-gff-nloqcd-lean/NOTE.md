# Next-to-leading-order QCD corrections to pion gravitational form factors: Constructive Lean 4 Universal NLO Perturbative Partition proving NLO pion D-term / gravitational form factor `fNlo` decomposed into tree-level NRQCD/twist-2 `fLo` and one-loop gluon-exchange correction `1 <= fRad` (`fLo + fRad = fNlo`) satisfies `fLo < fNlo` and `fNlo - fLo = fRad`.

- **Original Paper:** Jingshu Dai, Feng Feng, Yu Jia et al., [arXiv:2611.41527](https://arxiv.org/abs/2611.41527)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`817f3c7cf35c325d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pion_gff_nloqcd.py`](src/verify_pion_gff_nloqcd.py), [`lean/PionGffNloqcd.lean`](lean/PionGffNloqcd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jingshu Dai, Feng Feng, Yu Jia et al. ([arXiv:2611.41527](https://arxiv.org/abs/2611.41527), *Next-to-leading-order QCD corrections to pion gravitational form factors*) study Next-to-leading-order QCD corrections to pion gravitational form factors.

## Our Verified Contribution

1. **Universal NLO Perturbative Partition proving NLO pion D-term / gravitational form factor `fNlo` decomposed into tree-level NRQCD/twist-2 `fLo` and one-loop gluon-exchange correction `1 <= fRad` (`fLo + fRad = fNlo`) satisfies `fLo < fNlo` and `fNlo - fLo = fRad`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Pion Gravitational Form-Factor LO-Plus-NLO QCD Radiative Correction Identity) (Python `0/0/0`, `817f3c7cf35c325d`):** exact-Q/integer verification.
