# Simulation and Inference of Gaussian Whittle--Matérn Fields with Spatially Varying Smoothness: Constructive Lean 4 Universal Local-Smoothness Bracket proving spatially varying regularity `nuMin <= nuLoc <= nuMax` implies `nuMin <= nuMax` with exact additive range partition `(nuLoc - nuMin) + (nuMax - nuLoc) = nuMax - nuMin`

- **Original Paper:** Hamza Ruzayqat, Wenyu Lei, David Bolin, George Turkiyyah, Omar Knio, [arXiv:2612.05980](https://arxiv.org/abs/2612.05980)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`463d61198735d71a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_whittle_matern_var.py`](src/verify_whittle_matern_var.py), [`lean/WhittleMaternVar.lean`](lean/WhittleMaternVar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hamza Ruzayqat, Wenyu Lei, David Bolin, George Turkiyyah, Omar Knio ([arXiv:2612.05980](https://arxiv.org/abs/2612.05980), *Simulation and Inference of Gaussian Whittle--Matérn Fields with Spatially Varying Smoothness*) study Simulation and Inference of Gaussian Whittle--Matérn Fields with Spatially Varying Smoothness.

## Our Verified Contribution

1. **Universal Local-Smoothness Bracket proving spatially varying regularity `nuMin <= nuLoc <= nuMax` implies `nuMin <= nuMax` with exact additive range partition `(nuLoc - nuMin) + (nuMax - nuLoc) = nuMax - nuMin` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spatially Varying Whittle-Matérn Smoothness-Range Law) (Python `0/0/0`, `463d61198735d71a`):** exact-Q/integer verification.
