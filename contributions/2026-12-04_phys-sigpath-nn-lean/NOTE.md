# Building Neural Networks into the Physical Signal Path: Error Tolerance, Node Efficiency, and Injection Programming: Constructive Lean 4 Universal Signal-Path Noise-Tolerance Persistence proving that when injection programming error `eInj` plus physical channel noise `eChan` stay within decision margin `mDec` (`eInj + eChan <= mDec`), tightening either source (`eInj' <= eInj`, `eChan' <= eChan`) preserves zero classification flip `eInj' + eChan' <= mDec`

- **Original Paper:** Teng Wang, Songyuan Li, Xiangwei Zhu, [arXiv:2612.05118](https://arxiv.org/abs/2612.05118)
- **Date (UTC):** 2026-12-04T19:00:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1ec8f111a6d1e316`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_phys_sigpath_nn.py`](src/verify_phys_sigpath_nn.py), [`lean/PhysSigpathNn.lean`](lean/PhysSigpathNn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Teng Wang, Songyuan Li, Xiangwei Zhu ([arXiv:2612.05118](https://arxiv.org/abs/2612.05118), *Building Neural Networks into the Physical Signal Path: Error Tolerance, Node Efficiency, and Injection Programming*) study Building Neural Networks into the Physical Signal Path: Error Tolerance, Node Efficiency, and Injection Programming.

## Our Verified Contribution

1. **Universal Signal-Path Noise-Tolerance Persistence proving that when injection programming error `eInj` plus physical channel noise `eChan` stay within decision margin `mDec` (`eInj + eChan <= mDec`), tightening either source (`eInj' <= eInj`, `eChan' <= eChan`) preserves zero classification flip `eInj' + eChan' <= mDec` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Physical Signal-Path Neural Network Additive Noise-Tolerance Margin Bound) (Python `0/0/0`, `1ec8f111a6d1e316`):** exact-Q/integer verification.
