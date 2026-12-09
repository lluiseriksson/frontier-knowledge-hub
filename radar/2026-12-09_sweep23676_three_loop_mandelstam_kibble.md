# Sweep #23676 — Three-loop planar Feynman integrals for ee -> mumu and e mu -> e mu with one massive internal line (`arXiv:2612.10492`, Cycle #2555)

- **Date:** 2026-12-09
- **Paper:** *Three-loop planar Feynman integrals for ee -> mumu and e mu -> e mu with one massive internal line*, `arXiv:2612.10492` (`Multi-Loop Feynman Integrals, Mandelstam Kinematics & Kibble Boundaries (hep-ph)`)
- **Contribution:** [#21445 — `contributions/2026-12-09_three_loop_mandelstam_kibble/NOTE.md`](../contributions/2026-12-09_three_loop_mandelstam_kibble/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23581` | **Verifier SHA-256:** `1c7cb773859b9a3e1e957ec33f95189118cf97a7b1eca9f4c9aa6bac8a7b9ad1`
- **Verification:** **CLEAN PASS** — `python -W error verify_three_loop_mandelstam_kibble.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ThreeLoopMandelstamKibble.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q s-channel Kibble boundary, t-channel kinematic strip, and charge degree-8 partition checks
- Formalized 20 Init-only Lean 4.36.0 theorems including kibble_poly_pos, neg_t_neg_u_prod_nonneg, and threshold_excess_pos (ALL_ZERO_BAD)
