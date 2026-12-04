# Anion-displacement Polar Order in Incommensurate Antiferroelectrics for Ultra-high Efficiency Capacitive Storage: Constructive Lean 4 Universal charge-discharge hysteresis conservation proving recoverable energy plus dissipation (`eRec + eLoss = eChg`) caps recoverable energy (`eRec <= eChg`) and yields exact hysteresis loss `eLoss = eChg - eRec`

- **Original Paper:** Yongbo Fan, Chao Xu, Zhihong Luo, Chaoliang Zhang, Xiyang Wang, Lu Li, [arXiv:2612.00070](https://arxiv.org/abs/2612.00070)
- **Date (UTC):** 2026-12-04T07:17:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`889a972fda518b13`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_afe_cap_storage.py`](src/verify_afe_cap_storage.py), [`lean/AfeCapStorage.lean`](lean/AfeCapStorage.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yongbo Fan, Chao Xu, Zhihong Luo, Chaoliang Zhang, Xiyang Wang, Lu Li ([arXiv:2612.00070](https://arxiv.org/abs/2612.00070), *Anion-displacement Polar Order in Incommensurate Antiferroelectrics for Ultra-high Efficiency Capacitive Storage*) study Anion-displacement Polar Order in Incommensurate Antiferroelectrics for Ultra-high Efficiency Capacitive Storage.

## Our Verified Contribution

1. **Universal charge-discharge hysteresis conservation proving recoverable energy plus dissipation (`eRec + eLoss = eChg`) caps recoverable energy (`eRec <= eChg`) and yields exact hysteresis loss `eLoss = eChg - eRec` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Incommensurate Antiferroelectric Capacitive-Storage Energy Conservation) (Python `0/0/0`, `889a972fda518b13`):** exact-Q/integer verification.
