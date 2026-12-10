# Unconditional quantum advantage at the Razborov-Smolensky frontier (`arXiv:2612.15452`)

- **Cycle:** `#3392` | **Contrib:** `#26762` | **Sweep:** `#29853`
- **Opportunity ID:** `OPP-2026-12-10-29758`
- **Domain:** `Quantum Physics (quant-ph); Computational Complexity (cs.CC)`
- **Python Verifier (`-W error`):** [`verify_quantum_advantage_razborov_smolensky.py`](./verify_quantum_advantage_razborov_smolensky.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fe59330906bf14fdb594e2045fdd294f7203ec24e3b8a41ee5d3cc014216d5ef`
- **Lean 4.36.0 Module:** [`QuantumAdvantageRazborovSmolensky.lean`](./QuantumAdvantageRazborovSmolensky.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies heralded MOD_6 relation witnesses under cyclic column shifts sigma_r(M) in Good_p (def:heraldedmod6, eq:Goodp), strict QNC^0 vs AC^0[p] probability gap 99/100 - 2/3 = 97/300 > 3/10, and exact Z/6Z = Z/2Z x Z/3Z CRT splitting.

- Verified 3 exact quantum-complexity suites confirming heralded MOD_6 cyclic verification, 97/300 probability separation, and CRT decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including quantum_advantage_probability_gap, cyclic_shift_inverse_six, and error_probability_complement (ALL_ZERO_BAD)
