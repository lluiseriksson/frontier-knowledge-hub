# Sweep #3548 — Channel Trade-offs and Hardware Boundaries in Symmetry-Breaking Variational Quantum Eigensolvers: Constructive Lean 4 Universal variational Rayleigh-Ritz sandwich proving any symmetry-breaking ansatz energy `eSB` between exact ground energy `eGS` and symmetry-restricted energy `eSym` (`eGS <= eSB` and `eSB < eSym`) yields strictly smaller error relative to ground state (`eSB - eGS < eSym - eGS`) on `Int` (`arXiv:2612.00806`)

- **Date (UTC):** 2026-12-04T07:17:22Z
- **Original author(s):** Longhui Shen, Xudong Zhang, Bin Guo ([arXiv:2612.00806](https://arxiv.org/abs/2612.00806))
- **Contribution:** `contributions/2026-12-03_sym-break-vqe-lean` (#3447)
- **Verification:** Python `0/0/0` (`f474b51fa81a9fd5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal variational Rayleigh-Ritz sandwich proving any symmetry-breaking ansatz energy `eSB` between exact ground energy `eGS` and symmetry-restricted energy `eSym` (`eGS <= eSB` and `eSB < eSym`) yields strictly smaller error relative to ground state (`eSB - eGS < eSym - eGS`) on `Int` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Symmetry-Breaking VQE Variational Energy-Lowering Chain) (`0/0/0`):** exact arithmetic audit (`f474b51fa81a9fd5`).
