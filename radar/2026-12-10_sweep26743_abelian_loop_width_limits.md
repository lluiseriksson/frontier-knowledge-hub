# Sweep #26743 — Algebraic states and width limits in abelian loop kinematics (`arXiv:2612.09445`, Cycle #2952)

- **Date:** 2026-12-10
- **Paper:** *Algebraic states and width limits in abelian loop kinematics*, `arXiv:2612.09445` (`General Relativity & Quantum Cosmology (gr-qc)`)
- **Contribution:** [#24097 — `contributions/2026-12-10_abelian_loop_width_limits/NOTE.md`](../contributions/2026-12-10_abelian_loop_width_limits/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26648` | **Verifier SHA-256:** `e454e05a6dd8777880239844d8787810275b3ea972b2e54ffe86cac0390c6d2c`
- **Verification:** **CLEAN PASS** — `python -W error verify_abelian_loop_kinematics.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AbelianLoopWidthLimits.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Weyl 2-cocycle associativity, inverse-radius UV variance scaling r * Q_r = const, and Heisenberg uncertainty positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including weyl_cocycle_identity, symplectic_antisym, and robertson_determinant_min (ALL_ZERO_BAD)
