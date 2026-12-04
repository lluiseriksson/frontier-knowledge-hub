# Channel Trade-offs and Hardware Boundaries in Symmetry-Breaking Variational Quantum Eigensolvers: Constructive Lean 4 Universal variational Rayleigh-Ritz sandwich proving any symmetry-breaking ansatz energy `eSB` between exact ground energy `eGS` and symmetry-restricted energy `eSym` (`eGS <= eSB` and `eSB < eSym`) yields strictly smaller error relative to ground state (`eSB - eGS < eSym - eGS`) on `Int`

- **Original Paper:** Longhui Shen, Xudong Zhang, Bin Guo, [arXiv:2612.00806](https://arxiv.org/abs/2612.00806)
- **Date (UTC):** 2026-12-04T07:17:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f474b51fa81a9fd5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sym_break_vqe.py`](src/verify_sym_break_vqe.py), [`lean/SymBreakVqe.lean`](lean/SymBreakVqe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Longhui Shen, Xudong Zhang, Bin Guo ([arXiv:2612.00806](https://arxiv.org/abs/2612.00806), *Channel Trade-offs and Hardware Boundaries in Symmetry-Breaking Variational Quantum Eigensolvers*) study Channel Trade-offs and Hardware Boundaries in Symmetry-Breaking Variational Quantum Eigensolvers.

## Our Verified Contribution

1. **Universal variational Rayleigh-Ritz sandwich proving any symmetry-breaking ansatz energy `eSB` between exact ground energy `eGS` and symmetry-restricted energy `eSym` (`eGS <= eSB` and `eSB < eSym`) yields strictly smaller error relative to ground state (`eSB - eGS < eSym - eGS`) on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Symmetry-Breaking VQE Variational Energy-Lowering Chain) (Python `0/0/0`, `f474b51fa81a9fd5`):** exact-Q/integer verification.
