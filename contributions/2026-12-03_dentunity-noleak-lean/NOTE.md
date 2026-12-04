# DentUnity: One Deduplicated Dataset to Train and Evaluate Dental Classification, Detection and Segmentation: Constructive Lean 4 Universal split-integrity equivalence proving that removing `L <= R` train-test duplicate dental radiographs leaves `R - L` clean training samples, equaling `R` IFF zero test leakage existed (`L = 0`)

- **Original Paper:** Hamza Jasim, Zangir Iklassov, Yutong Xie, Ian Reid, [arXiv:2612.03671](https://arxiv.org/abs/2612.03671)
- **Date (UTC):** 2026-12-04T04:50:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9d65ea1f7e2ae680`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dentunity_noleak.py`](src/verify_dentunity_noleak.py), [`lean/DentunityNoleak.lean`](lean/DentunityNoleak.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hamza Jasim, Zangir Iklassov, Yutong Xie, Ian Reid ([arXiv:2612.03671](https://arxiv.org/abs/2612.03671), *DentUnity: One Deduplicated Dataset to Train and Evaluate Dental Classification, Detection and Segmentation*) study DentUnity: One Deduplicated Dataset to Train and Evaluate Dental Classification, Detection and Segmentation.

## Our Verified Contribution

1. **Universal split-integrity equivalence proving that removing `L <= R` train-test duplicate dental radiographs leaves `R - L` clean training samples, equaling `R` IFF zero test leakage existed (`L = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DentUnity Deduplicated Multi-Task Dental Split Zero-Leakage Equivalence) (Python `0/0/0`, `9d65ea1f7e2ae680`):** exact-Q/integer verification.
