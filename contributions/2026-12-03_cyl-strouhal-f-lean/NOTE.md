# A Unified Comparison of Full-Order CFD, Reduced Order Models, and Physics-Informed Neural Networks for Cylinder-Wake Dynamics: Constructive Lean 4 Universal Strouhal vortex-shedding scaling theorem (`f * D = St * U`, `St > 0`, `U1 < U2`)

- **Original Paper:** Hassaan Idrees, Mazhar Shehzad, Nemo Malhomme, Muhammad Sajid, Andrea Mola et al., [arXiv:2612.01432](https://arxiv.org/abs/2612.01432)
- **Date (UTC):** 2026-12-03T22:41:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0a061714cd6011ad`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cyl_strouhal_f.py`](src/verify_cyl_strouhal_f.py), [`lean/CylStrouhalF.lean`](lean/CylStrouhalF.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hassaan Idrees, Mazhar Shehzad, Nemo Malhomme, Muhammad Sajid, Andrea Mola et al. ([arXiv:2612.01432](https://arxiv.org/abs/2612.01432), *A Unified Comparison of Full-Order CFD, Reduced Order Models, and Physics-Informed Neural Networks for Cylinder-Wake Dynamics*) study A Unified Comparison of Full-Order CFD, Reduced Order Models, and Physics-Informed Neural Networks for Cylinder-Wake Dynamics.

## Our Verified Contribution

1. **Universal Strouhal vortex-shedding scaling theorem (`f * D = St * U`, `St > 0`, `U1 < U2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cylinder-Wake CFD / ROM / PINN Dynamics: Strouhal Vortex-Shedding Law) (Python `0/0/0`, `0a061714cd6011ad`):** exact-Q/integer verification.
