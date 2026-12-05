# Variable Platooning for Modular Autonomous Vehicles in Last-Mile Logistics: Constructive Lean 4 Universal Platooning Savings Identity proving coupling `1 <= k` modular pods at lower per-pod platoon cost `cPl < cInd` strictly lowers total last-mile cost `k * cPl < k * cInd` with exact savings `k * (cInd - cPl)`.

- **Original Paper:** Rongchao Yang, Peng Sun, W. Y. Szeto, Junfang Tian, Rui Jiang, [arXiv:2612.05018](https://arxiv.org/abs/2612.05018)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`24ba2a3832fb258c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_var_platoon_mav.py`](src/verify_var_platoon_mav.py), [`lean/VarPlatoonMav.lean`](lean/VarPlatoonMav.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rongchao Yang, Peng Sun, W. Y. Szeto, Junfang Tian, Rui Jiang ([arXiv:2612.05018](https://arxiv.org/abs/2612.05018), *Variable Platooning for Modular Autonomous Vehicles in Last-Mile Logistics*) study Variable Platooning for Modular Autonomous Vehicles in Last-Mile Logistics.

## Our Verified Contribution

1. **Universal Platooning Savings Identity proving coupling `1 <= k` modular pods at lower per-pod platoon cost `cPl < cInd` strictly lowers total last-mile cost `k * cPl < k * cInd` with exact savings `k * (cInd - cPl)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Modular Autonomous Vehicle Variable-Platooning Cost Reduction) (Python `0/0/0`, `24ba2a3832fb258c`):** exact-Q/integer verification.
