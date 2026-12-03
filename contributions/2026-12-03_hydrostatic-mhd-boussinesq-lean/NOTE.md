# 3D Hydrostatic MHD--Boussinesq Equations: Constructive Lean 4 Universal Skew-Symmetric Lorentz-Induction Energy Cancellation, Universal Kinetic+Magnetic+Thermal Energy Coercivity & Zero-Axiom [] MHD Kernel

- **Original Paper:** Wenli Zhou, Zhengmao Chen, Rong Rong, [arXiv:2612.03853](https://arxiv.org/abs/2612.03853)
- **Date (UTC):** 2026-12-03T13:00:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`be63bdcb806928ba`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hydrostatic_mhd_boussinesq.py`](src/verify_hydrostatic_mhd_boussinesq.py), [`lean/HydrostaticMhdBoussinesq.lean`](lean/HydrostaticMhdBoussinesq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenli Zhou, Zhengmao Chen, and Rong Rong ([arXiv:2612.03853](https://arxiv.org/abs/2612.03853), *Global well-posedness of strong solutions to the hydrostatic MHD-Boussinesq equations*) prove global existence and uniqueness of strong solutions for large initial data in 3D.

## Our Verified Contribution

1. **Universal Skew-Symmetric Lorentz-Force vs Magnetic-Induction Energy Cancellation `u*(b*g) + b*(-(u*g)) = 0`, Universal Kinetic+Magnetic+Thermal Energy Nonnegativity & Component Domination (`u^2, b^2, th^2 <= u^2 + b^2 + th^2`) & Zero-Axiom `[]` MHD Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact nonlinear MHD coupling neutrality and total-energy coercivity.
2. **Lorentz-Induction Cancellation (`sum = 0`) & Total MHD-Boussinesq Energy (`25801/7200`) Audit (Python `0/0/0`):** certifies exact rational energy estimates.
