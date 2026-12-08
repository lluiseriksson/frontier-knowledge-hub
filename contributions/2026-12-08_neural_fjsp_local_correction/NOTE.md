# Local Correction Mitigates Neural Constructive Suboptimality in Flexible Job-Shop Scheduling (`arXiv:2612.11039`)

- **Cycle:** `#1919` | **Contrib:** `#18430` | **Sweep:** `#19926`
- **Opportunity ID:** `OPP-2026-12-08-19956`
- **Domain:** `Combinatorial Optimization & Neural Scheduling (math.OC)`
- **Python Verifier (`-W error`):** [`verify_neural_fjsp_local_correction.py`](./verify_neural_fjsp_local_correction.py) — `CHECKS=279`, `OVERALL: ALL PASS`, `CERT_SHA256=e790d9f5ffdc3cd005d25821fb54b564b70192051d92476d791e0ab9437053ee`
- **Lean 4.36.0 Module:** [`lean/NeuralFjspLocalCorrection.lean`](./lean/NeuralFjspLocalCorrection.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves factor-2 regime separation q^dagger = d_2/(2 d_1) < Q^* = d_2/d_1 and exact potential descent for PIPS post-hoc local correction in neural constructive FJSP.

- Verified 279 exact-Q checks for logistic bound 1/4 - q(1-q) = (q-1/2)^2, antisymmetric H_rat strict monotonicity, rational Gibbs conservation, and kappa_dec = (d_2/2)(1-xi_bar)
- Formalized 20 Init-only Lean 4.36.0 theorems establishing logistic_max_identity, odds_strict_mono, PIPS drift balance, and threshold separation (ALL_ZERO_BAD)
