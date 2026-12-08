# Cycle #1995 — Nonreciprocal Friction & Steady-State Temperature Partition (`arXiv:2612.11619`)

- **Paper:** Carlos Rey, *Friction changes the temperature partition in a liquid with nonreciprocal forces and reveals the memory of interspecies energy exchange*, [`arXiv:2612.11619`](https://arxiv.org/abs/2612.11619) (`cond-mat.stat-mech`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_nonreciprocal_friction_temp_partition.py`](./verify_nonreciprocal_friction_temp_partition.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/NonreciprocalFrictionTempPartition.lean`](./lean/NonreciprocalFrictionTempPartition.lean)

## Verified Core Results
1. **Weighted Thermal Conservation & Friction-Coupled Partition Ratio (`eq:twobaths`, `eq:sum`, `eq:ratio`):** With nonreciprocity $|\Delta| < 1$ and exchange fraction $x = \nu_{\mathrm{ex}}/(\gamma + \nu_{\mathrm{ex}}) \in [0, 1]$, the unique steady state of the pseudomass relaxation ODE satisfies $T_A = T_b \frac{1 - \Delta x}{1 - \Delta}$ and $T_B = T_b \frac{1 + \Delta x}{1 + \Delta}$, enforcing exact linear conservation $(1 - \Delta)T_A + (1 + \Delta)T_B = 2 T_b$ and exact partition ratio $\frac{T_A}{T_B} = \frac{1+\Delta}{1-\Delta}\cdot\frac{1-\Delta x}{1+\Delta x}$.
2. **Undamped Ivlev Limit & Overdamped Equipartition Bridge (`eq:ivlev`):** Setting $x = 0$ recovers the Hamiltonian pseudomass ratio $T_A/T_B = (1+\Delta)/(1-\Delta)$, whereas $x = 1$ collapses both temperatures to $T_A = T_B = T_b$; monotonic interpolation holds on $x \in [0,1]$.
