# Sweep #30887 — UpMimic: Unified Physical Grounding of Heterogeneous Motion and Diverse Shapes in Human-Object Interaction (`arXiv:2612.17239`, Cycle #3536)

- **Date:** 2026-12-11
- **Paper:** *UpMimic: Unified Physical Grounding of Heterogeneous Motion and Diverse Shapes in Human-Object Interaction*, `arXiv:2612.17239` (`Computer Vision and Pattern Recognition (cs.CV)`)
- **Contribution:** [#27651 — `contributions/2026-12-11_upmimic_physical_hoi_grounding/NOTE.md`](../contributions/2026-12-11_upmimic_physical_hoi_grounding/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30347` | **Verifier SHA-256:** `2a816861861da77a70c8d282a130c446fe58179f5fd33beb9b7b8b3da5348efe`
- **Verification:** **CLEAN PASS** — `python -W error verify_upmimic_physical_hoi_grounding.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UpmimicPhysicalHoiGrounding.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q physical-HOI suites confirming 90.1%/89.7%/70.0% success hierarchy, clipped horizon N, and range-prior hinge vanishing in [l_j, u_j]
- Formalized 20 Init-only Lean 4.36.0 theorems including clip_budget_bounded_upper, range_prior_in_bounds_zero, and mocap_success_901_permille (ALL_ZERO_BAD)
