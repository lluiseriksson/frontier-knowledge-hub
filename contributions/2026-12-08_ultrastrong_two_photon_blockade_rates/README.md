# Cycle #2148 — Ultrastrong Coupling Two-Photon Blockade Decay & Lindblad Trace (`arXiv:2612.11423`)

- **Paper:** Hang-Hang Han, Zu-Jian Ying, *Two-photon blockade in ultrastrong-coupling regime: Cascade decay dispensable*, [`arXiv:2612.11423`](https://arxiv.org/abs/2612.11423) (`quant-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_ultrastrong_two_photon_blockade_rates.py`](./verify_ultrastrong_two_photon_blockade_rates.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/UltrastrongTwoPhotonBlockadeRates.lean`](./lean/UltrastrongTwoPhotonBlockadeRates.lean)

## Verified Core Results
1. **Dressed-State Jump Rate Scaling (`eq:t10`):** Exact rational checks on $\Gamma_{jk}^c = \gamma_c \frac{|\Delta_{jk}|}{\omega_0} |C_{jk}^{(c)}|^2 \ge 0$ confirming zero transition rate at degeneracy $\Delta_{jk} = 0$ and positivity for distinct dressed levels $E_j > E_k$.
2. **Master Equation Trace Conservation (`Lindblad`):** Exact check on diagonal density-matrix population balance $\sum_{j} \dot{\rho}_{jj} = 0$ across 3 dressed levels under dissipative jump channels cleanly in $\mathbb{Q}$.
