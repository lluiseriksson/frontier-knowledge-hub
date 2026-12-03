# Implementation of spin- and polarisation-resolved QED processes in the particle-in-cell code EPOCH: Constructive Lean 4 Universal Stokes linear-polarization cap theorem (`P² = (Ix - Iy)² / (Ix + Iy)² <= 1`)

- **Original Paper:** Zheyuan Chen, Diana Gorlova, Chris Ridgers, [arXiv:2612.03815](https://arxiv.org/abs/2612.03815)
- **Date (UTC):** 2026-12-03T22:40:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d731e52aafb83d62`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_epoch_qed_stokes.py`](src/verify_epoch_qed_stokes.py), [`lean/EpochQedStokes.lean`](lean/EpochQedStokes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zheyuan Chen, Diana Gorlova, Chris Ridgers ([arXiv:2612.03815](https://arxiv.org/abs/2612.03815), *Implementation of spin- and polarisation-resolved QED processes in the particle-in-cell code EPOCH*) study Implementation of spin- and polarisation-resolved QED processes in the particle-in-cell code EPOCH.

## Our Verified Contribution

1. **Universal Stokes linear-polarization cap theorem (`P² = (Ix - Iy)² / (Ix + Iy)² <= 1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spin- & Polarisation-Resolved QED in `EPOCH`: Stokes Polarization-Degree Cap) (Python `0/0/0`, `d731e52aafb83d62`):** exact-Q/integer verification.
