# Activated Cellulose-Enabled Multilayer Fluorinated Polyimide Film for High-Temperature Energy Storage: Constructive Lean 4 Universal Charge-Discharge Conservation proving discharged dielectric energy `uDis <= uCh` and hysteresis loss `uCh - uDis` satisfy `uDis + (uCh - uDis) = uCh`, achieving lossless ideal efficiency iff `uDis = uCh`.

- **Original Paper:** Yao Su, Xin Yang, Yongbo Fan, Weijia Wang, Huiqing Fan, [arXiv:2612.05456](https://arxiv.org/abs/2612.05456)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`023227755f55c3c7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cell_fpi_cap.py`](src/verify_cell_fpi_cap.py), [`lean/CellFpiCap.lean`](lean/CellFpiCap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yao Su, Xin Yang, Yongbo Fan, Weijia Wang, Huiqing Fan ([arXiv:2612.05456](https://arxiv.org/abs/2612.05456), *Activated Cellulose-Enabled Multilayer Fluorinated Polyimide Film for High-Temperature Energy Storage*) study Activated Cellulose-Enabled Multilayer Fluorinated Polyimide Film for High-Temperature Energy Storage.

## Our Verified Contribution

1. **Universal Charge-Discharge Conservation proving discharged dielectric energy `uDis <= uCh` and hysteresis loss `uCh - uDis` satisfy `uDis + (uCh - uDis) = uCh`, achieving lossless ideal efficiency iff `uDis = uCh`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multilayer Fluorinated Polyimide Dielectric Capacitor Energy-Efficiency Balance) (Python `0/0/0`, `023227755f55c3c7`):** exact-Q/integer verification.
