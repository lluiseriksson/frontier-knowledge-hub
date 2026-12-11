# Sweep #30381 — Scaling Backward-Differentiable Beam Dynamics Simulations with the Adjoint Method: Reversibility Is All You Need (`arXiv:2612.17314`, Cycle #3475)

- **Date:** 2026-12-11
- **Paper:** *Scaling Backward-Differentiable Beam Dynamics Simulations with the Adjoint Method: Reversibility Is All You Need*, `arXiv:2612.17314` (`Accelerator Physics (physics.acc-ph); Machine Learning (cs.LG); Computational Physics (physics.comp-ph)`)
- **Contribution:** [#27230 — `contributions/2026-12-11_adjoint_symplectic_beam_dynamics/NOTE.md`](../contributions/2026-12-11_adjoint_symplectic_beam_dynamics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30286` | **Verifier SHA-256:** `2f0485069ae22440da400a848f335ade9e53d0810fb72395a4515aefc552b9dc`
- **Verification:** **CLEAN PASS** — `python -W error verify_adjoint_symplectic_beam_dynamics.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AdjointSymplecticBeamDynamics.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q beam-dynamics suites confirming symplectic FODO Jacobian identities, reversible drift/kick recovery, and VJP dot-product duality
- Formalized 20 Init-only Lean 4.36.0 theorems including adjoint_vjp_duality_2x2, symplectic_inv_2x2_00, and o1_memory_beats_tape (ALL_ZERO_BAD)
