# Sweep #5084 — Building Neural Networks into the Physical Signal Path: Error Tolerance, Node Efficiency, and Injection Programming: Constructive Lean 4 Universal Signal-Path Noise-Tolerance Persistence proving that when injection programming error `eInj` plus physical channel noise `eChan` stay within decision margin `mDec` (`eInj + eChan <= mDec`), tightening either source (`eInj' <= eInj`, `eChan' <= eChan`) preserves zero classification flip `eInj' + eChan' <= mDec` (`arXiv:2612.05118`)

- **Date (UTC):** 2026-12-04T19:00:16Z
- **Original author(s):** Teng Wang, Songyuan Li, Xiangwei Zhu ([arXiv:2612.05118](https://arxiv.org/abs/2612.05118))
- **Contribution:** `contributions/2026-12-04_phys-sigpath-nn-lean` (#4938)
- **Verification:** Python `0/0/0` (`1ec8f111a6d1e316`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Signal-Path Noise-Tolerance Persistence proving that when injection programming error `eInj` plus physical channel noise `eChan` stay within decision margin `mDec` (`eInj + eChan <= mDec`), tightening either source (`eInj' <= eInj`, `eChan' <= eChan`) preserves zero classification flip `eInj' + eChan' <= mDec` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Physical Signal-Path Neural Network Additive Noise-Tolerance Margin Bound) (`0/0/0`):** exact arithmetic audit (`1ec8f111a6d1e316`).
