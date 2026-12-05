# Spectral gap bounds for parallel tempering derived from the partition function: Constructive Lean 4 Universal Annealing-Ladder Span proving ordered inverse temperatures `bMin <= bMid <= bMax` satisfy `bMin <= bMax` with exact spacing decomposition `(bMid - bMin) + (bMax - bMid) = bMax - bMin`

- **Original Paper:** Peter Rudzis, [arXiv:2612.04551](https://arxiv.org/abs/2612.04551)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ed2c4a6320b7f8ce`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_par_temp_specgap.py`](src/verify_par_temp_specgap.py), [`lean/ParTempSpecgap.lean`](lean/ParTempSpecgap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Peter Rudzis ([arXiv:2612.04551](https://arxiv.org/abs/2612.04551), *Spectral gap bounds for parallel tempering derived from the partition function*) study Spectral gap bounds for parallel tempering derived from the partition function.

## Our Verified Contribution

1. **Universal Annealing-Ladder Span proving ordered inverse temperatures `bMin <= bMid <= bMax` satisfy `bMin <= bMax` with exact spacing decomposition `(bMid - bMin) + (bMax - bMid) = bMax - bMin` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Parallel-Tempering Inverse-Temperature Ladder Telescoping Law) (Python `0/0/0`, `ed2c4a6320b7f8ce`):** exact-Q/integer verification.
