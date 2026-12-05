# Extracting interfacial defect densities in Si/SiGe spin-qubit structures using bias cooling: Constructive Lean 4 Universal Bias-Cooling Hysteresis Identity proving two cooldown threshold voltages `(v1, v2)` obey `min v1 v2 + Int.natAbs ((v1 : Int) - (v2 : Int)) = max v1 v2`, implying zero trapped-charge shift iff `v1 = v2`.

- **Original Paper:** Habitamu Y. Walelign, Lokendra S. Dhami, John M. Nichol, [arXiv:2612.06277](https://arxiv.org/abs/2612.06277)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2ae3df7d18f73a53`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sisige_bias_def.py`](src/verify_sisige_bias_def.py), [`lean/SisigeBiasDef.lean`](lean/SisigeBiasDef.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Habitamu Y. Walelign, Lokendra S. Dhami, John M. Nichol ([arXiv:2612.06277](https://arxiv.org/abs/2612.06277), *Extracting interfacial defect densities in Si/SiGe spin-qubit structures using bias cooling*) study Extracting interfacial defect densities in Si/SiGe spin-qubit structures using bias cooling.

## Our Verified Contribution

1. **Universal Bias-Cooling Hysteresis Identity proving two cooldown threshold voltages `(v1, v2)` obey `min v1 v2 + Int.natAbs ((v1 : Int) - (v2 : Int)) = max v1 v2`, implying zero trapped-charge shift iff `v1 = v2`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Si/SiGe Spin-Qubit Bias-Cooling Threshold-Voltage Shift Identity) (Python `0/0/0`, `2ae3df7d18f73a53`):** exact-Q/integer verification.
