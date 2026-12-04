# AcouSplat: Feed-Forward Acoustic Gaussian Fields for Novel-View Binaural Synthesis: Constructive Lean 4 Universal binaural sum-difference bijection proving total binaural energy `el + er` and interaural level difference `el - er` uniquely recover both ear channels (`(el + er) + (el - er) = 2 * el` and `(el + er) - (el - er) = 2 * er`)

- **Original Paper:** Hakan \c{C}apuk, Andrew Bond, O\u{g}uz Ka\u{g}an Hitit, Gizem \c{C}eliker, Erkut Erdem, Aykut Erdem, [arXiv:2612.03694](https://arxiv.org/abs/2612.03694)
- **Date (UTC):** 2026-12-04T04:50:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3ad4eb0c0e9dc440`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_acousplat_binaural.py`](src/verify_acousplat_binaural.py), [`lean/AcousplatBinaural.lean`](lean/AcousplatBinaural.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hakan \c{C}apuk, Andrew Bond, O\u{g}uz Ka\u{g}an Hitit, Gizem \c{C}eliker, Erkut Erdem, Aykut Erdem ([arXiv:2612.03694](https://arxiv.org/abs/2612.03694), *AcouSplat: Feed-Forward Acoustic Gaussian Fields for Novel-View Binaural Synthesis*) study AcouSplat: Feed-Forward Acoustic Gaussian Fields for Novel-View Binaural Synthesis.

## Our Verified Contribution

1. **Universal binaural sum-difference bijection proving total binaural energy `el + er` and interaural level difference `el - er` uniquely recover both ear channels (`(el + er) + (el - er) = 2 * el` and `(el + er) - (el - er) = 2 * er`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AcouSplat Binaural Left-Right Channel Energy & Interaural Level-Difference Inversion) (Python `0/0/0`, `3ad4eb0c0e9dc440`):** exact-Q/integer verification.
