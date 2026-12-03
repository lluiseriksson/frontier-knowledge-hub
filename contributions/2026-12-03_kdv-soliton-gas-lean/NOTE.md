# Long-time computations of KdV and mKdV soliton gases: Constructive Lean 4 Universal Bare-Soliton Velocity Monotonicity (4*e1^2 < 4*e2^2), Positive Phase-Shift Kernel (4*e1*e2 > 0) & Elastic Velocity Conservation

- **Original Paper:** Cade Ballew, Deniz Bilman, Thomas Trogdon, [arXiv:2612.02725](https://arxiv.org/abs/2612.02725)
- **Date (UTC):** 2026-12-03T17:03:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`07a5b0b52feb72bf`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_kdv_soliton_gas.py`](src/verify_kdv_soliton_gas.py), [`lean/KdvSolitonGas.lean`](lean/KdvSolitonGas.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cade Ballew, Deniz Bilman, Thomas Trogdon ([arXiv:2612.02725](https://arxiv.org/abs/2612.02725), *Long-time computations of KdV and mKdV soliton gases*) develop a numerical method for long-time evolution of KdV and focusing mKdV soliton gases superimposed with additional solitons.

## Our Verified Contribution

1. **Universal Bare-Soliton Velocity Monotonicity (4*e1^2 < 4*e2^2), Positive Phase-Shift Kernel (4*e1*e2 > 0) & Elastic Velocity Conservation (Lean 4 `4/4`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q KdV Dispersion & Elastic 2-Soliton Collision Audit (Python `0/0/0`, `07a5b0b52feb72bf`):** exact-Q/integer verification.
