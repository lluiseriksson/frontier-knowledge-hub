# Fault-tolerant quantum simulation of diatomic molecule--surface reactive scattering on fitted potential energy surfaces (`arXiv:2612.11020`)

- **Cycle:** `#1923` | **Contrib:** `#18434` | **Sweep:** `#19930`
- **Opportunity ID:** `OPP-2026-12-08-19960`
- **Domain:** `Fault-Tolerant Quantum Simulation (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_quantum_scattering_fixed_point_error.py`](./verify_quantum_scattering_fixed_point_error.py) — `CHECKS=859`, `OVERALL: ALL PASS`, `CERT_SHA256=a5f93277b21abc5db559dc2de33a001fec82d4a29b019c891e535d0432a6b7d3`
- **Lean 4.36.0 Module:** [`lean/QuantumScatteringFixedPointError.lean`](./lean/QuantumScatteringFixedPointError.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves reversible fixed-point multiplication error <= (q+1)2^{-l}, non-restoring binary division accuracy < 2^{-n}, and Strang-Trotter 1/12 propagation bounds.

- Verified 859 exact binary/Fraction checks simulating bit-sliced truncated multiplication, non-restoring division, and Strang-Trotter bitwidth bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for truncErrUlps <= l, Nat.div_add_mod division ULP brackets, and dyadic register monotonicity (ALL_ZERO_BAD)
