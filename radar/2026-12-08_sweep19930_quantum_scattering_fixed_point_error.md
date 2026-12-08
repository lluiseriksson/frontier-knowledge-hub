# Sweep #19930 — Fault-tolerant quantum simulation of diatomic molecule--surface reactive scattering on fitted potential energy surfaces (`arXiv:2612.11020`, Cycle #1923)

- **Date:** 2026-12-08
- **Paper:** *Fault-tolerant quantum simulation of diatomic molecule--surface reactive scattering on fitted potential energy surfaces*, `arXiv:2612.11020` (`Fault-Tolerant Quantum Simulation (quant-ph)`)
- **Contribution:** [#18434 — `contributions/2026-12-08_quantum_scattering_fixed_point_error/NOTE.md`](../contributions/2026-12-08_quantum_scattering_fixed_point_error/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19960` | **Verifier SHA-256:** `a5f93277b21abc5db559dc2de33a001fec82d4a29b019c891e535d0432a6b7d3`
- **Verification:** **CLEAN PASS** — `python -W error verify_quantum_scattering_fixed_point_error.py` -> `CHECKS=859`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuantumScatteringFixedPointError.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 859 exact binary/Fraction checks simulating bit-sliced truncated multiplication, non-restoring division, and Strang-Trotter bitwidth bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for truncErrUlps <= l, Nat.div_add_mod division ULP brackets, and dyadic register monotonicity (ALL_ZERO_BAD)
