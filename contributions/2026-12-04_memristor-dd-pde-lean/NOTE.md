# A review on drift-diffusion equations for memristors: mathematical and numerical analysis: Constructive Lean 4 Universal Drift-Diffusion Vacancy Conservation proving mobile-electron plus oxygen-vacancy mass `mElec + mVac = mTot` satisfy `mElec <= mTot ∧ mTot - mElec = mVac`

- **Original Paper:** Ansgar Jüngel, [arXiv:2612.01205](https://arxiv.org/abs/2612.01205)
- **Date (UTC):** 2026-12-04T12:06:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1fdbe23c2e87c1f6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_memristor_dd_pde.py`](src/verify_memristor_dd_pde.py), [`lean/MemristorDdPde.lean`](lean/MemristorDdPde.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ansgar Jüngel ([arXiv:2612.01205](https://arxiv.org/abs/2612.01205), *A review on drift-diffusion equations for memristors: mathematical and numerical analysis*) study A review on drift-diffusion equations for memristors: mathematical and numerical analysis.

## Our Verified Contribution

1. **Universal Drift-Diffusion Vacancy Conservation proving mobile-electron plus oxygen-vacancy mass `mElec + mVac = mTot` satisfy `mElec <= mTot ∧ mTot - mElec = mVac` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Memristor Drift-Diffusion Carrier-Vacancy Mass Conservation) (Python `0/0/0`, `1fdbe23c2e87c1f6`):** exact-Q/integer verification.
