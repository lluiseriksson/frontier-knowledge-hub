# Sweep #25207 — The F-points of reductive groups with simply connected derived subgroups (`arXiv:2612.09970`, Cycle #2751)

- **Date:** 2026-12-09
- **Paper:** *The F-points of reductive groups with simply connected derived subgroups*, `arXiv:2612.09970` (`Representation Theory & Algebraic Groups, F-Points Spinor Sequences (math.RT)`)
- **Contribution:** [#22771 — `contributions/2026-12-09_reductive_fpoints_spinor_exact_seq/NOTE.md`](../contributions/2026-12-09_reductive_fpoints_spinor_exact_seq/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25112` | **Verifier SHA-256:** `84338349b5bae611d9c0bcc1526eee7283f47abeb9503fb59caa7c4703aeb282`
- **Verification:** **CLEAN PASS** — `python -W error verify_reductive_fpoints_spinor.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ReductiveFPointsSpinorSeq.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q/Z suites covering Cl^0(Q^3) spinor-norm multiplicativity (nu=98), exact GL_2(F_7) subgroups (2016), and fiber intersections
- Formalized 20 Init-only Lean 4.36.0 theorems including gaussNorm_brahmagupta_mul, det2_mul_hom, and fiberIndexSize_additive (ALL_ZERO_BAD)
