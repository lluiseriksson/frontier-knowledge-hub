# Sweep #20073 — The disruption index measures reference counts, not breakthroughs (`arXiv:2612.11597`, Cycle #2066)

- **Date:** 2026-12-08
- **Paper:** *The disruption index measures reference counts, not breakthroughs*, `arXiv:2612.11597` (`Scientometrics & Disruption Index Dilution (cs.DL, cs.SI)`)
- **Contribution:** [#18577 — `contributions/2026-12-08_disruption_index_reference_bounds/NOTE.md`](../contributions/2026-12-08_disruption_index_reference_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20103` | **Verifier SHA-256:** `907e51e7fef2281780c423692ce42dc7e6bd16640272dae065f801b5bfbd2d73`
- **Verification:** **CLEAN PASS** — `python -W error verify_disruption_index_reference_bounds.py` -> `CHECKS=7`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DisruptionIndexReferenceBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 7 exact-Q CD_t, mCD_t, and normalized N_R evaluations showing strict magnitude dilution as N_R increases
- Formalized 20 Init-only Lean 4.36.0 theorems including cdNum_le_den, neg_den_le_cdNum, and nrNorm_anti_refs (ALL_ZERO_BAD)
