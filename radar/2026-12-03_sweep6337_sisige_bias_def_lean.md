# Sweep #6337 — Extracting interfacial defect densities in Si/SiGe spin-qubit structures using bias cooling: Constructive Lean 4 Universal Bias-Cooling Hysteresis Identity proving two cooldown threshold voltages `(v1, v2)` obey `min v1 v2 + Int.natAbs ((v1 : Int) - (v2 : Int)) = max v1 v2`, implying zero trapped-charge shift iff `v1 = v2`. (`arXiv:2612.06277`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Habitamu Y. Walelign, Lokendra S. Dhami, John M. Nichol ([arXiv:2612.06277](https://arxiv.org/abs/2612.06277))
- **Contribution:** `contributions/2026-12-04_sisige-bias-def-lean` (#6124)
- **Verification:** Python `0/0/0` (`2ae3df7d18f73a53`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Bias-Cooling Hysteresis Identity proving two cooldown threshold voltages `(v1, v2)` obey `min v1 v2 + Int.natAbs ((v1 : Int) - (v2 : Int)) = max v1 v2`, implying zero trapped-charge shift iff `v1 = v2`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Si/SiGe Spin-Qubit Bias-Cooling Threshold-Voltage Shift Identity) (`0/0/0`):** exact arithmetic audit (`2ae3df7d18f73a53`).
