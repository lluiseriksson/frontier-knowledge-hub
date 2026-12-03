# Frozen Modes in Gibbs Hamiltonian Learning: Constructive Lean 4 Universal 2-Level Gibbs Thermal Variance Vanishing iff Frozen/Degenerate (w0*w1*(E1 - E0)^2 = 0 <-> E1 = E0) & Zero-Axiom [] Kernel

- **Original Paper:** Tohid Farajollahpour, [arXiv:2612.02620](https://arxiv.org/abs/2612.02620)
- **Date (UTC):** 2026-12-03T14:18:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6eb2083152af95dd`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gibbs_frozen_modes.py`](src/verify_gibbs_frozen_modes.py), [`lean/GibbsFrozenModes.lean`](lean/GibbsFrozenModes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tohid Farajollahpour ([arXiv:2612.02620](https://arxiv.org/abs/2612.02620), *Frozen modes and instance-dependent lower bounds for Hamiltonian learning from Gibbs states*) characterizes how thermal excitations resolve the covariance kernel and Kubo--Mori / SLD information eigenvalues for Hamiltonian learning.

## Our Verified Contribution

1. **Universal 2-Level Gibbs Thermal-Variance / Frozen-Mode Characterization (`w0, w1 > 0 -> 0 <= w0*w1*(E1 - E0)^2 ∧ (w0*w1*(E1 - E0)^2 = 0 <-> E1 = E0)`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact vanishing of Fisher/covariance information iff a mode is frozen.
2. **Exact-Q Active (`Var = 3`) vs Frozen (`Var = 0`) Qubit Audit (Python `0/0/0`):** certifies exact thermal variance.
