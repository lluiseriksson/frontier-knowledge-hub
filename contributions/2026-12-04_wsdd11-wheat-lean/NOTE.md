# WSDD11: A Comprehensive Benchmark Dataset and Baseline for Wheat Disease Recognition: Constructive Lean 4 Universal Agricultural-Benchmark Split Conservation proving healthy wheat images `nHeal` plus 10-category diseased images `nDis` (`nHeal + nDis = nTot`) satisfy `nHeal <= nTot ∧ nTot - nHeal = nDis`

- **Original Paper:** Yuli Zhang, Shijie Wang, Haojie Li, Hong Zhang, Dong Zhang, Kamel A. Abd-Elsalam, [arXiv:2612.05085](https://arxiv.org/abs/2612.05085)
- **Date (UTC):** 2026-12-04T19:00:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5162f5624ad921c8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wsdd11_wheat.py`](src/verify_wsdd11_wheat.py), [`lean/Wsdd11Wheat.lean`](lean/Wsdd11Wheat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuli Zhang, Shijie Wang, Haojie Li, Hong Zhang, Dong Zhang, Kamel A. Abd-Elsalam ([arXiv:2612.05085](https://arxiv.org/abs/2612.05085), *WSDD11: A Comprehensive Benchmark Dataset and Baseline for Wheat Disease Recognition*) study WSDD11: A Comprehensive Benchmark Dataset and Baseline for Wheat Disease Recognition.

## Our Verified Contribution

1. **Universal Agricultural-Benchmark Split Conservation proving healthy wheat images `nHeal` plus 10-category diseased images `nDis` (`nHeal + nDis = nTot`) satisfy `nHeal <= nTot ∧ nTot - nHeal = nDis` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (WSDD11 Wheat-Disease Benchmark Healthy-vs-Diseased Dataset Conservation) (Python `0/0/0`, `5162f5624ad921c8`):** exact-Q/integer verification.
