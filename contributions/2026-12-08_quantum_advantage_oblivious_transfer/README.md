# Quantum Advantage for All-or-Nothing Oblivious Transfer (`arXiv:2612.11461`)

Pure-stdlib exact rational probability verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of classical vs quantum Rabin oblivious transfer bounds (arXiv:2612.11461):

- Exact verification of classical-quantum trace-distance additivity $\mathrm{dis}(\rho^0_{XB}, \rho^1_{XB}) = \sum_x P_X(x) \mathrm{dis}(\rho^{x,0}_B, \rho^{x,1}_B)$.
- Verification of classical semi-honest lower bounds $2\varepsilon_A + \varepsilon_B \ge \min(p, 1-p)$ and $2\varepsilon_A + \varepsilon_B + 5\varepsilon_C \ge \min(p, 1-p)$ alongside Holenstein prediction decomposition.

## Files
- `verify_quantum_advantage_oblivious_transfer.py` — pure-stdlib zero-float TV & OT verifier.
- `lean/QuantumAdvantageObliviousTransfer.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
