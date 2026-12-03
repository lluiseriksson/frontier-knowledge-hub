# Optimization of error diffusion for digital micromirror devices: Constructive Lean 4 Universal Floyd–Steinberg brightness-conservation theorem (`w = (7, 3, 5, 1) / 16`)

- **Original Paper:** Edvinas Gvozdiovas, Ian B. Spielman, [arXiv:2612.03763](https://arxiv.org/abs/2612.03763)
- **Date (UTC):** 2026-12-03T22:40:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`01596297a4615311`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dmd_error_diffusion.py`](src/verify_dmd_error_diffusion.py), [`lean/DmdErrorDiffusion.lean`](lean/DmdErrorDiffusion.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Edvinas Gvozdiovas, Ian B. Spielman ([arXiv:2612.03763](https://arxiv.org/abs/2612.03763), *Optimization of error diffusion for digital micromirror devices*) study Optimization of error diffusion for digital micromirror devices.

## Our Verified Contribution

1. **Universal Floyd–Steinberg brightness-conservation theorem (`w = (7, 3, 5, 1) / 16`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Digital Micromirror Device Halftoning: Floyd–Steinberg Error-Diffusion Conservation) (Python `0/0/0`, `01596297a4615311`):** exact-Q/integer verification.
