# The disruption index measures reference counts, not breakthroughs (`arXiv:2612.11597`)

- **Cycle:** `#2066` | **Contrib:** `#18577` | **Sweep:** `#20073`
- **Opportunity ID:** `OPP-2026-12-08-20103`
- **Domain:** `Scientometrics & Disruption Index Dilution (cs.DL, cs.SI)`
- **Python Verifier (`-W error`):** [`verify_disruption_index_reference_bounds.py`](./verify_disruption_index_reference_bounds.py) — `CHECKS=7`, `OVERALL: ALL PASS`, `CERT_SHA256=907e51e7fef2281780c423692ce42dc7e6bd16640272dae065f801b5bfbd2d73`
- **Lean 4.36.0 Module:** [`lean/DisruptionIndexReferenceBounds.lean`](./lean/DisruptionIndexReferenceBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies disruption index enclosure CD_t = (N_F-N_B)/(N_F+N_B+N_R) in [-1, 1], N_R reference-count dilution, and clamped reference normalization.

- Verified 7 exact-Q CD_t, mCD_t, and normalized N_R evaluations showing strict magnitude dilution as N_R increases
- Formalized 20 Init-only Lean 4.36.0 theorems including cdNum_le_den, neg_den_le_cdNum, and nrNorm_anti_refs (ALL_ZERO_BAD)
