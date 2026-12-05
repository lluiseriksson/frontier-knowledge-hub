# Origins of noise robustness in binary-amplitude wavefront shaping: Constructive Lean 4 Universal Binary-Mask Survival Bound proving that when `err < act <= nModes` DMD pixels flip under measurement noise, strictly positive uncorrupted active modes `act - err >= 1` remain with exact conservation `(act - err) + err + (nModes - act) = nModes`.

- **Original Paper:** Hakan Alıcı, Hasan Yılmaz, [arXiv:2612.04741](https://arxiv.org/abs/2612.04741)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`be60ba8ffda942fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_binamp_wfs_snr.py`](src/verify_binamp_wfs_snr.py), [`lean/BinampWfsSnr.lean`](lean/BinampWfsSnr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hakan Alıcı, Hasan Yılmaz ([arXiv:2612.04741](https://arxiv.org/abs/2612.04741), *Origins of noise robustness in binary-amplitude wavefront shaping*) study Origins of noise robustness in binary-amplitude wavefront shaping.

## Our Verified Contribution

1. **Universal Binary-Mask Survival Bound proving that when `err < act <= nModes` DMD pixels flip under measurement noise, strictly positive uncorrupted active modes `act - err >= 1` remain with exact conservation `(act - err) + err + (nModes - act) = nModes`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Binary-Amplitude Wavefront Shaping Noise Robustness Budget) (Python `0/0/0`, `be60ba8ffda942fe`):** exact-Q/integer verification.
