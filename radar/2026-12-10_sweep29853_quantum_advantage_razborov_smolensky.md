# Sweep #29853 — Unconditional quantum advantage at the Razborov-Smolensky frontier (`arXiv:2612.15452`, Cycle #3392)

- **Date:** 2026-12-10
- **Paper:** *Unconditional quantum advantage at the Razborov-Smolensky frontier*, `arXiv:2612.15452` (`Quantum Physics (quant-ph); Computational Complexity (cs.CC)`)
- **Contribution:** [#26762 — `contributions/2026-12-10_quantum_advantage_razborov_smolensky/NOTE.md`](../contributions/2026-12-10_quantum_advantage_razborov_smolensky/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29758` | **Verifier SHA-256:** `fe59330906bf14fdb594e2045fdd294f7203ec24e3b8a41ee5d3cc014216d5ef`
- **Verification:** **CLEAN PASS** — `python -W error verify_quantum_advantage_razborov_smolensky.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuantumAdvantageRazborovSmolensky.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact quantum-complexity suites confirming heralded MOD_6 cyclic verification, 97/300 probability separation, and CRT decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including quantum_advantage_probability_gap, cyclic_shift_inverse_six, and error_probability_complement (ALL_ZERO_BAD)
