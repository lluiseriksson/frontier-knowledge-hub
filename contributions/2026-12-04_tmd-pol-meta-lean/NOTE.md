# Polaritonic Metasurfaces From Two-Dimensional Semiconductors: Constructive Lean 4 Universal Upper/Lower Polariton Rabi Symmetry proving resonant coupling `1 <= gRabi < w0` splits lower `(w0 - gRabi)` and upper `(w0 + gRabi)` polariton branches by exact Rabi splitting `(w0 + gRabi) - (w0 - gRabi) = 2 * gRabi` while conserving trace `(w0 - gRabi) + (w0 + gRabi) = 2 * w0`.

- **Original Paper:** Hiram E. Diaz Berrios, Oriol Rubies-Bigorda, Valentin Walther, [arXiv:2612.05972](https://arxiv.org/abs/2612.05972)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3fef714130f29277`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tmd_pol_meta.py`](src/verify_tmd_pol_meta.py), [`lean/TmdPolMeta.lean`](lean/TmdPolMeta.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hiram E. Diaz Berrios, Oriol Rubies-Bigorda, Valentin Walther ([arXiv:2612.05972](https://arxiv.org/abs/2612.05972), *Polaritonic Metasurfaces From Two-Dimensional Semiconductors*) study Polaritonic Metasurfaces From Two-Dimensional Semiconductors.

## Our Verified Contribution

1. **Universal Upper/Lower Polariton Rabi Symmetry proving resonant coupling `1 <= gRabi < w0` splits lower `(w0 - gRabi)` and upper `(w0 + gRabi)` polariton branches by exact Rabi splitting `(w0 + gRabi) - (w0 - gRabi) = 2 * gRabi` while conserving trace `(w0 - gRabi) + (w0 + gRabi) = 2 * w0`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (2D Semiconductor Polaritonic Metasurface Rabi-Splitting Identity) (Python `0/0/0`, `3fef714130f29277`):** exact-Q/integer verification.
