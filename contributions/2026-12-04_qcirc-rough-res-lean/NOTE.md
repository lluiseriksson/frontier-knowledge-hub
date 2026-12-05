# Measuring the Roughness of Quasi-Circular Interfaces at Finite Resolution: Constructive Lean 4 Universal Resolution-Bias Variance Split proving measured quasi-circular roughness variance `wObs` decomposed into intrinsic interface roughness `wTrue` plus finite-pixel resolution bias `1 <= wPix` (`wTrue + wPix = wObs`) satisfies `wTrue < wObs` and `wObs - wTrue = wPix`.

- **Original Paper:** Ralph Bulanadi, Asraful Haque, Sumner B. Harris et al., [arXiv:2611.34556](https://arxiv.org/abs/2611.34556)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0de429756a052ab6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qcirc_rough_res.py`](src/verify_qcirc_rough_res.py), [`lean/QcircRoughRes.lean`](lean/QcircRoughRes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ralph Bulanadi, Asraful Haque, Sumner B. Harris et al. ([arXiv:2611.34556](https://arxiv.org/abs/2611.34556), *Measuring the Roughness of Quasi-Circular Interfaces at Finite Resolution*) study Measuring the Roughness of Quasi-Circular Interfaces at Finite Resolution.

## Our Verified Contribution

1. **Universal Resolution-Bias Variance Split proving measured quasi-circular roughness variance `wObs` decomposed into intrinsic interface roughness `wTrue` plus finite-pixel resolution bias `1 <= wPix` (`wTrue + wPix = wObs`) satisfies `wTrue < wObs` and `wObs - wTrue = wPix`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Finite-Resolution Quasi-Circular Interface True-Roughness vs Pixelation-Bias Split) (Python `0/0/0`, `0de429756a052ab6`):** exact-Q/integer verification.
