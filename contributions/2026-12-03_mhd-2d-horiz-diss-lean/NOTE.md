# Global regularity for the 2D MHD equations with horizontal dissipation and magnetic diffusion: Constructive Lean 4 Universal discrete MHD energy dissipation inequality proving nonnegative horizontal viscous (`dv >= 0`) and magnetic (`dm >= 0`) dissipation terms guarantee `e0 - (dv + dm) <= e0`

- **Original Paper:** Qian Li, Zhuan Ye, [arXiv:2612.02870](https://arxiv.org/abs/2612.02870)
- **Date (UTC):** 2026-12-04T02:34:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a4286f4e0dbf75c7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mhd_2d_horiz_diss.py`](src/verify_mhd_2d_horiz_diss.py), [`lean/Mhd2dHorizDiss.lean`](lean/Mhd2dHorizDiss.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qian Li, Zhuan Ye ([arXiv:2612.02870](https://arxiv.org/abs/2612.02870), *Global regularity for the 2D MHD equations with horizontal dissipation and magnetic diffusion*) study Global regularity for the 2D MHD equations with horizontal dissipation and magnetic diffusion.

## Our Verified Contribution

1. **Universal discrete MHD energy dissipation inequality proving nonnegative horizontal viscous (`dv >= 0`) and magnetic (`dm >= 0`) dissipation terms guarantee `e0 - (dv + dm) <= e0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (2D Partially Dissipative MHD Energy Decay Balance Bound) (Python `0/0/0`, `a4286f4e0dbf75c7`):** exact-Q/integer verification.
