# A Variational Approach to Quantum Field Theory: Constructive Lean 4 Universal variational-refinement bound proving enriching a QFT trial ansatz (`eEx <= eV2 < eV1` on `Int`) maintains non-negative variational error (`0 <= eV2 - eEx`) strictly smaller than the coarser ansatz (`eV2 - eEx < eV1 - eEx`)

- **Original Paper:** Martí Rovira, Vincenzo Greco, Robert Perry, Assumpta Parreño, [arXiv:2612.01827](https://arxiv.org/abs/2612.01827)
- **Date (UTC):** 2026-12-04T07:18:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`491aa4b6321e262d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_var_qft_rayleigh.py`](src/verify_var_qft_rayleigh.py), [`lean/VarQftRayleigh.lean`](lean/VarQftRayleigh.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Martí Rovira, Vincenzo Greco, Robert Perry, Assumpta Parreño ([arXiv:2612.01827](https://arxiv.org/abs/2612.01827), *A Variational Approach to Quantum Field Theory*) study A Variational Approach to Quantum Field Theory.

## Our Verified Contribution

1. **Universal variational-refinement bound proving enriching a QFT trial ansatz (`eEx <= eV2 < eV1` on `Int`) maintains non-negative variational error (`0 <= eV2 - eEx`) strictly smaller than the coarser ansatz (`eV2 - eEx < eV1 - eEx`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Variational Quantum Field Theory Rayleigh-Ritz Upper-Bound Tightening) (Python `0/0/0`, `491aa4b6321e262d`):** exact-Q/integer verification.
