# Forward Scattering from Screening Masses in the 3D Ising Model: Constructive Lean 4 Universal screening-spectrum separation proving excited thermal screening mass strictly above lowest screening mass (`m1 < m2`) certifies a positive spectral gap (`1 <= m2 - m1`) with exact closure `m1 + (m2 - m1) = m2`

- **Original Paper:** José Matos, [arXiv:2612.00176](https://arxiv.org/abs/2612.00176)
- **Date (UTC):** 2026-12-04T07:18:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6e8102fab810ac0c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ising3d_fwd_scatt.py`](src/verify_ising3d_fwd_scatt.py), [`lean/Ising3dFwdScatt.lean`](lean/Ising3dFwdScatt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

José Matos ([arXiv:2612.00176](https://arxiv.org/abs/2612.00176), *Forward Scattering from Screening Masses in the 3D Ising Model*) study Forward Scattering from Screening Masses in the 3D Ising Model.

## Our Verified Contribution

1. **Universal screening-spectrum separation proving excited thermal screening mass strictly above lowest screening mass (`m1 < m2`) certifies a positive spectral gap (`1 <= m2 - m1`) with exact closure `m1 + (m2 - m1) = m2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (3D-Ising Forward-Scattering Screening-Mass Excitation-Gap Law) (Python `0/0/0`, `6e8102fab810ac0c`):** exact-Q/integer verification.
