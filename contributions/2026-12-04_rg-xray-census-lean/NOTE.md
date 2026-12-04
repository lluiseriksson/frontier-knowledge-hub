# Getting Active: An X-ray census of red giant stars: Constructive Lean 4 Universal X-ray census conservation proving partitioning surveyed red giants into X-ray-active (`nAct`) and quiescent (`nQuiet`) stars (`nAct + nQuiet = nRG`) bounds active count (`nAct <= nRG`) and fixes `nQuiet = nRG - nAct`

- **Original Paper:** Cheyanne Shariat, Kareem El-Badry, Jim Fuller, Facundo Pérez Paolino, Antonio C. Rodriguez, Domani Sharkey, [arXiv:2612.00141](https://arxiv.org/abs/2612.00141)
- **Date (UTC):** 2026-12-04T07:17:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`37d2c478f63ae232`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rg_xray_census.py`](src/verify_rg_xray_census.py), [`lean/RgXrayCensus.lean`](lean/RgXrayCensus.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cheyanne Shariat, Kareem El-Badry, Jim Fuller, Facundo Pérez Paolino, Antonio C. Rodriguez, Domani Sharkey ([arXiv:2612.00141](https://arxiv.org/abs/2612.00141), *Getting Active: An X-ray census of red giant stars*) study Getting Active: An X-ray census of red giant stars.

## Our Verified Contribution

1. **Universal X-ray census conservation proving partitioning surveyed red giants into X-ray-active (`nAct`) and quiescent (`nQuiet`) stars (`nAct + nQuiet = nRG`) bounds active count (`nAct <= nRG`) and fixes `nQuiet = nRG - nAct` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Red-Giant X-Ray Census Active-vs-Quiescent Population Partition) (Python `0/0/0`, `37d2c478f63ae232`):** exact-Q/integer verification.
