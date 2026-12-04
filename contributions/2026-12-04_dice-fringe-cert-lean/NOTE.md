# Don't Roll the DiCE: Diffusion Certificates for Error Detection in Single-Shot Fringe Projection Profilometry: Constructive Lean 4 Universal Profilometry-Certificate Conservation proving depth-map pixels `pTot` split into diffusion-certified `pCert` and error-flagged `pFlag` (`pCert + pFlag = pTot`) satisfy `pCert <= pTot ∧ pTot - pCert = pFlag`

- **Original Paper:** Rhys G. Evans, Siddhartha Mishra, Sam Van der Jeught, [arXiv:2612.05368](https://arxiv.org/abs/2612.05368)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a559348657b8d0f4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dice_fringe_cert.py`](src/verify_dice_fringe_cert.py), [`lean/DiceFringeCert.lean`](lean/DiceFringeCert.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rhys G. Evans, Siddhartha Mishra, Sam Van der Jeught ([arXiv:2612.05368](https://arxiv.org/abs/2612.05368), *Don't Roll the DiCE: Diffusion Certificates for Error Detection in Single-Shot Fringe Projection Profilometry*) study Don't Roll the DiCE: Diffusion Certificates for Error Detection in Single-Shot Fringe Projection Profilometry.

## Our Verified Contribution

1. **Universal Profilometry-Certificate Conservation proving depth-map pixels `pTot` split into diffusion-certified `pCert` and error-flagged `pFlag` (`pCert + pFlag = pTot`) satisfy `pCert <= pTot ∧ pTot - pCert = pFlag` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DiCE Fringe-Projection Profilometry Certified-vs-Flagged Pixel Conservation) (Python `0/0/0`, `a559348657b8d0f4`):** exact-Q/integer verification.
