# An adaptive Boris correction for magnetohydrodynamics: Constructive Lean 4 Universal MHD CFL-relaxation bound proving Boris-capped Alfvén speed (`vBoris < vAlfven`) strictly lowers single-step Courant displacement (`dt * vBoris < dt * vAlfven`) for every positive timestep `1 <= dt`

- **Original Paper:** Chong-Chong He, [arXiv:2612.00378](https://arxiv.org/abs/2612.00378)
- **Date (UTC):** 2026-12-04T07:17:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e95f6d5fdd339b24`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_boris_mhd_adapt.py`](src/verify_boris_mhd_adapt.py), [`lean/BorisMhdAdapt.lean`](lean/BorisMhdAdapt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chong-Chong He ([arXiv:2612.00378](https://arxiv.org/abs/2612.00378), *An adaptive Boris correction for magnetohydrodynamics*) study An adaptive Boris correction for magnetohydrodynamics.

## Our Verified Contribution

1. **Universal MHD CFL-relaxation bound proving Boris-capped Alfvén speed (`vBoris < vAlfven`) strictly lowers single-step Courant displacement (`dt * vBoris < dt * vAlfven`) for every positive timestep `1 <= dt` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Adaptive Boris-MHD Reduced-Alfvén-Speed CFL Stability Dominance) (Python `0/0/0`, `e95f6d5fdd339b24`):** exact-Q/integer verification.
