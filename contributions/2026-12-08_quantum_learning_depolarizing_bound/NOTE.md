# Absence and Presence of Noise-Robust Quantum Learning Advantage (`arXiv:2612.11662`)

- **Cycle:** `#2007` | **Contrib:** `#18518` | **Sweep:** `#20014`
- **Opportunity ID:** `OPP-2026-12-08-20044`
- **Domain:** `Quantum Learning Theory & Noisy Channels (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_quantum_learning_depolarizing_bound.py`](./verify_quantum_learning_depolarizing_bound.py) — `CHECKS=24`, `OVERALL: ALL PASS`, `CERT_SHA256=6485aef041135ea2dab744003d73db271985ea508c0b98c45509af7683144cc5`
- **Lean 4.36.0 Module:** [`lean/QuantumLearningDepolarizingBound.lean`](./lean/QuantumLearningDepolarizingBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Certifies multiqubit depolarizing expansion weights sum_S (1-p)^{|S|} p^{n-|S|} = 1, purity decay (1-p)^2, and stabilizer weight nu(H) = sum (2/3)^wt.

- Verified 24 exact-Q binomial channel normalizations, 2x2 depolarizing purity bounds, repetition-code nu(H)=4/3, and depth decays
- Formalized 20 Init-only Lean 4.36.0 theorems including noiseRetention_add_p, purityExcessScaled_max_depol, and globalTraceBound_monotone_bG (ALL_ZERO_BAD)
