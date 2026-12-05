# Hollow-Core Fibre Optical Parametric Oscillators: Constructive Lean 4 Universal Parametric Energy Conservation proving three-wave mixing pump frequency `wP = wS + wI` with positive signal and idler frequencies `1 <= wS, wI` strictly bounds both generated bands below the pump (`wS < wP ∧ wI < wP`) with exact recovery `wP - wS = wI`.

- **Original Paper:** Abdelrahman Almeghari, Ian A. Davidson, Francesco Poletti, John C. Travers, Federico Belli, [arXiv:2612.05464](https://arxiv.org/abs/2612.05464)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9f8155f7b17386c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hcf_opo_param.py`](src/verify_hcf_opo_param.py), [`lean/HcfOpoParam.lean`](lean/HcfOpoParam.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abdelrahman Almeghari, Ian A. Davidson, Francesco Poletti, John C. Travers, Federico Belli ([arXiv:2612.05464](https://arxiv.org/abs/2612.05464), *Hollow-Core Fibre Optical Parametric Oscillators*) study Hollow-Core Fibre Optical Parametric Oscillators.

## Our Verified Contribution

1. **Universal Parametric Energy Conservation proving three-wave mixing pump frequency `wP = wS + wI` with positive signal and idler frequencies `1 <= wS, wI` strictly bounds both generated bands below the pump (`wS < wP ∧ wI < wP`) with exact recovery `wP - wS = wI`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hollow-Core Fibre OPO Photon-Energy Conservation Identity) (Python `0/0/0`, `9f8155f7b17386c4`):** exact-Q/integer verification.
