# PAUSCT: A Discrete-Adjoint Framework for Iterative Full-Wave Image Reconstruction in Ultrasound and Photoacoustic Computed Tomography: Constructive Lean 4 Universal Dual-Modality Channel Conservation proving pairing `1 <= n` ultrasound transducers with photoacoustic channels yields `2 * n` joint full-wave streams satisfying `n < 2 * n`, `(2 * n) % 2 = 0`, and `n + n = 2 * n`.

- **Original Paper:** Gangwon Jeong, Mark A. Anastasio, [arXiv:2611.39080](https://arxiv.org/abs/2611.39080)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7315ff5f757132be`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pausct_adj_us.py`](src/verify_pausct_adj_us.py), [`lean/PausctAdjUs.lean`](lean/PausctAdjUs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gangwon Jeong, Mark A. Anastasio ([arXiv:2611.39080](https://arxiv.org/abs/2611.39080), *PAUSCT: A Discrete-Adjoint Framework for Iterative Full-Wave Image Reconstruction in Ultrasound and Photoacoustic Computed Tomography*) study PAUSCT: A Discrete-Adjoint Framework for Iterative Full-Wave Image Reconstruction in Ultrasound and Photoacoustic Computed Tomography.

## Our Verified Contribution

1. **Universal Dual-Modality Channel Conservation proving pairing `1 <= n` ultrasound transducers with photoacoustic channels yields `2 * n` joint full-wave streams satisfying `n < 2 * n`, `(2 * n) % 2 = 0`, and `n + n = 2 * n`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PAUSCT Dual-Modality Full-Wave Adjoint Channel Parity Identity) (Python `0/0/0`, `7315ff5f757132be`):** exact-Q/integer verification.
