# Classical algorithms for quantum many-body systems in equilibrium (`arXiv:2612.15446`)

- **Cycle:** `#3398` | **Contrib:** `#26768` | **Sweep:** `#29859`
- **Opportunity ID:** `OPP-2026-12-10-29764`
- **Domain:** `Quantum Physics (quant-ph); Strongly Correlated Electrons (cond-mat.str-el)`
- **Python Verifier (`-W error`):** [`verify_classical_quantum_equilibrium.py`](./verify_classical_quantum_equilibrium.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=22910000495c0f4ba101a5eacfc53b2dfe0d13cd0b290c4926d35b59fdd7f70e`
- **Lean 4.36.0 Module:** [`ClassicalQuantumEquilibrium.lean`](./ClassicalQuantumEquilibrium.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies signed Kronecker-delta crossing identity delta_{ac} delta_{bd} = delta_{ad} delta_{bc} + (b-a)*(d-c) (eq:methods-signed-crossing), PSD Gram trace pairing G(A,B;O) >= 0 (eq:unified-framework-gram), and normalized local Hamiltonian convex operator-norm bound [-I <= H_bar <= I] (eq:norm-proxy).

- Verified 3 exact-Q quantum equilibrium tensor-contraction suites confirming signed crossing deltas, PSD Gram trace positivity, and convex normalized Hamiltonian norm bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including gram_trace_psd_nonneg, signed_crossing_anti_pair, and weyl_eigenvalue_perturbation (ALL_ZERO_BAD)
