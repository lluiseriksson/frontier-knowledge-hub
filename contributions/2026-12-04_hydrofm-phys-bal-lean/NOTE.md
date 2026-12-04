# HydroFM: Toward a Hydrological Foundation Model through Process-Informed Adaptation: Constructive Lean 4 Universal Watershed Water-Balance Identity proving precipitation `P = Q + ET + dS` enforces exact storage change `dS = P - Q - ET` over signed integers

- **Original Paper:** Yutong Bi, Xiaofeng Liu, Yuan Yang, Carson Dudley, Reiden Magdaleno, William S. Currie, [arXiv:2612.00328](https://arxiv.org/abs/2612.00328)
- **Date (UTC):** 2026-12-04T12:06:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`53fcb3ca631f40b2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hydrofm_phys_bal.py`](src/verify_hydrofm_phys_bal.py), [`lean/HydrofmPhysBal.lean`](lean/HydrofmPhysBal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yutong Bi, Xiaofeng Liu, Yuan Yang, Carson Dudley, Reiden Magdaleno, William S. Currie ([arXiv:2612.00328](https://arxiv.org/abs/2612.00328), *HydroFM: Toward a Hydrological Foundation Model through Process-Informed Adaptation*) study HydroFM: Toward a Hydrological Foundation Model through Process-Informed Adaptation.

## Our Verified Contribution

1. **Universal Watershed Water-Balance Identity proving precipitation `P = Q + ET + dS` enforces exact storage change `dS = P - Q - ET` over signed integers (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HydroFM Watershed Mass-Balance Conservation Identity) (Python `0/0/0`, `53fcb3ca631f40b2`):** exact-Q/integer verification.
