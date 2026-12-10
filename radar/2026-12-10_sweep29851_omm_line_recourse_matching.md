# Sweep #29851 — A Constant-Competitive Algorithm for Online Metric Matching on the Line with o(log n) Amortized Recourse (`arXiv:2612.15455`, Cycle #3390)

- **Date:** 2026-12-10
- **Paper:** *A Constant-Competitive Algorithm for Online Metric Matching on the Line with o(log n) Amortized Recourse*, `arXiv:2612.15455` (`Data Structures and Algorithms (cs.DS)`)
- **Contribution:** [#26760 — `contributions/2026-12-10_omm_line_recourse_matching/NOTE.md`](../contributions/2026-12-10_omm_line_recourse_matching/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29756` | **Verifier SHA-256:** `365302702bd384e1ad19b0627c40730ade9da807b06dbf47c7c1daf84d470519`
- **Verification:** **CLEAN PASS** — `python -W error verify_omm_line_recourse_matching.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OmmLineRecourseMatching.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q online matching suites confirming disjoint OPT superadditivity, (3+1/2)-competitive sequence execution, and augmenting symmetric-difference sizing
- Formalized 20 Init-only Lean 4.36.0 theorems including metric_line_triangle, augmenting_path_cardinality, and recourse_step_monotone (ALL_ZERO_BAD)
