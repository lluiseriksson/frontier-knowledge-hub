# Sweep #20599 — NeuralFock: Learning the Density Matrix via Idempotent Representation (`arXiv:2612.11410`, Cycle #2147)

- **Date:** 2026-12-08
- **Paper:** *NeuralFock: Learning the Density Matrix via Idempotent Representation*, `arXiv:2612.11410` (`Neural Density Matrix Functional Theory & Quantum Chemistry (physics.chem-ph, quant-ph)`)
- **Contribution:** [#18813 — `contributions/2026-12-08_neural_fock_lowdin_idempotence/NOTE.md`](../contributions/2026-12-08_neural_fock_lowdin_idempotence/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20629` | **Verifier SHA-256:** `9b8707e22e8656a528ba648c8544a2817d571e218c4d003275afa582bef445f5`
- **Verification:** **CLEAN PASS** — `python -W error verify_neural_fock_lowdin_idempotence.py` -> `CHECKS=2`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NeuralFockLowdinIdempotence.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 2 exact-Q 2x2 Lowdin density matrices checking tr(P) = N_e, P^2 = P, and self-consistent Fock commutator orthogonality
- Formalized 20 Init-only Lean 4.36.0 theorems including idempGap_even_complement, conjElem_idemp_scalar, and tangent_proj_orthog (ALL_ZERO_BAD)
