# Cycle #2170 — Charged-Sector Modular Hamiltonian & Offset Conjugation (`arXiv:2612.11352`)

- **Paper:** Roberto Longo, Paolo Palumbo, *On charged sectors and entropy in QFT*, [`arXiv:2612.11352`](https://arxiv.org/abs/2612.11352) (`hep-th`, `gr-qc`, `math-ph`, `math.OA`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_charged_sector_modular_offset.py`](./verify_charged_sector_modular_offset.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/ChargedSectorModularOffset.lean`](./lean/ChargedSectorModularOffset.lean)

## Verified Core Results
1. **Conjugate Sector Modular Reflection (`eq:17`):** Exact rational checks on $\beta_0 K_\rho = \log d(\rho) - \log D_r(\omega,\phi) + \mu_\rho$ and conjugate reflection $K_\rho + K_{\overline\rho} = 0$, $d(\rho) = d(\overline\rho) \ge 1$, preserving total offset symmetry.
2. **Clock-System Constraint (`eq:1`, `H_tot`):** Exact verification of Wheeler-DeWitt composite annihilation $(H_C + H_S)\Psi = 0$ and modular shift balance across tensor factors.
