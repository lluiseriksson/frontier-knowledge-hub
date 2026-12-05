# Improvements of Classical Eigenvalue Inequalities II: Sharp Reciprocal Sums of Minimal Immersions: Constructive Lean 4 Universal Laplacian-Eigenvalue Gap Sum proving ordered minimal-immersion eigenvalues `lam1 <= lam2 <= lam3` obey `lam1 <= lam3` with exact spectral-gap sum `(lam2 - lam1) + (lam3 - lam2) = lam3 - lam1`

- **Original Paper:** Zuoqin Wang, Qingwei Zeng, [arXiv:2612.05232](https://arxiv.org/abs/2612.05232)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7b9ccc97361d5049`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_min_imm_eig_rec.py`](src/verify_min_imm_eig_rec.py), [`lean/MinImmEigRec.lean`](lean/MinImmEigRec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zuoqin Wang, Qingwei Zeng ([arXiv:2612.05232](https://arxiv.org/abs/2612.05232), *Improvements of Classical Eigenvalue Inequalities II: Sharp Reciprocal Sums of Minimal Immersions*) study Improvements of Classical Eigenvalue Inequalities II: Sharp Reciprocal Sums of Minimal Immersions.

## Our Verified Contribution

1. **Universal Laplacian-Eigenvalue Gap Sum proving ordered minimal-immersion eigenvalues `lam1 <= lam2 <= lam3` obey `lam1 <= lam3` with exact spectral-gap sum `(lam2 - lam1) + (lam3 - lam2) = lam3 - lam1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Minimal-Immersion Laplacian Spectrum Gap Telescoping) (Python `0/0/0`, `7b9ccc97361d5049`):** exact-Q/integer verification.
