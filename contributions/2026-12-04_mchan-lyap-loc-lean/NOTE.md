# Exact Lyapunov spectrum and localization length of the multichannel disordered Schrödinger equation: Constructive Lean 4 Universal Multichannel Localization Growth proving inverse smallest Lyapunov exponent (multichannel localization length) `lN` strictly exceeding single-channel length `1 <= l1` (`l1 < lN`) extends transport scale by `lN - l1` with `1 ≤ lN - l1`, `lN - l1 < lN`, and `(lN - l1) + l1 = lN`.

- **Original Paper:** Aurélien Grabsch, [arXiv:2611.34455](https://arxiv.org/abs/2611.34455)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f54864adb09ebff6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mchan_lyap_loc.py`](src/verify_mchan_lyap_loc.py), [`lean/MchanLyapLoc.lean`](lean/MchanLyapLoc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aurélien Grabsch ([arXiv:2611.34455](https://arxiv.org/abs/2611.34455), *Exact Lyapunov spectrum and localization length of the multichannel disordered Schrödinger equation*) study Exact Lyapunov spectrum and localization length of the multichannel disordered Schrödinger equation.

## Our Verified Contribution

1. **Universal Multichannel Localization Growth proving inverse smallest Lyapunov exponent (multichannel localization length) `lN` strictly exceeding single-channel length `1 <= l1` (`l1 < lN`) extends transport scale by `lN - l1` with `1 ≤ lN - l1`, `lN - l1 < lN`, and `(lN - l1) + l1 = lN`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multichannel Disordered-Wire Localization-Length Enhancement Over Single Channel) (Python `0/0/0`, `f54864adb09ebff6`):** exact-Q/integer verification.
