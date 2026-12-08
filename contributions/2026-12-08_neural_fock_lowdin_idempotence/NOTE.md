# NeuralFock: Learning the Density Matrix via Idempotent Representation (`arXiv:2612.11410`)

- **Cycle:** `#2147` | **Contrib:** `#18813` | **Sweep:** `#20599`
- **Opportunity ID:** `OPP-2026-12-08-20629`
- **Domain:** `Neural Density Matrix Functional Theory & Quantum Chemistry (physics.chem-ph, quant-ph)`
- **Python Verifier (`-W error`):** [`verify_neural_fock_lowdin_idempotence.py`](./verify_neural_fock_lowdin_idempotence.py) — `CHECKS=2`, `OVERALL: ALL PASS`, `CERT_SHA256=9b8707e22e8656a528ba648c8544a2817d571e218c4d003275afa582bef445f5`
- **Lean 4.36.0 Module:** [`lean/NeuralFockLowdinIdempotence.lean`](./lean/NeuralFockLowdinIdempotence.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Lowdin similarity conjugation P^2 = P, McWeeny idempotence polynomial p^2 - p, and commutator tangent orthogonality [P, F] = 0.

- Verified 2 exact-Q 2x2 Lowdin density matrices checking tr(P) = N_e, P^2 = P, and self-consistent Fock commutator orthogonality
- Formalized 20 Init-only Lean 4.36.0 theorems including idempGap_even_complement, conjElem_idemp_scalar, and tangent_proj_orthog (ALL_ZERO_BAD)
