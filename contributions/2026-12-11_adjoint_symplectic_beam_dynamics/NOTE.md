# Scaling Backward-Differentiable Beam Dynamics Simulations with the Adjoint Method: Reversibility Is All You Need (`arXiv:2612.17314`)

- **Cycle:** `#3475` | **Contrib:** `#27230` | **Sweep:** `#30381`
- **Opportunity ID:** `OPP-2026-12-11-30286`
- **Domain:** `Accelerator Physics (physics.acc-ph); Machine Learning (cs.LG); Computational Physics (physics.comp-ph)`
- **Python Verifier (`-W error`):** [`verify_adjoint_symplectic_beam_dynamics.py`](./verify_adjoint_symplectic_beam_dynamics.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2f0485069ae22440da400a848f335ade9e53d0810fb72395a4515aefc552b9dc`
- **Lean 4.36.0 Module:** [`AdjointSymplecticBeamDynamics.lean`](./AdjointSymplecticBeamDynamics.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies symplectic Jacobian identity M^T J M = J & tape-free reversible adjoint identity M^T = -J M^{-1} J (eq:symplectic), exact VJP inner-product conservation, and O(1) memory vs O(N) tape savings (39 quads, 1000 turns, 3.6x overhead).

- Verified 3 exact-Q beam-dynamics suites confirming symplectic FODO Jacobian identities, reversible drift/kick recovery, and VJP dot-product duality
- Formalized 20 Init-only Lean 4.36.0 theorems including adjoint_vjp_duality_2x2, symplectic_inv_2x2_00, and o1_memory_beats_tape (ALL_ZERO_BAD)
