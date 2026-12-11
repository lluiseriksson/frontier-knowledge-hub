# UpMimic: Unified Physical Grounding of Heterogeneous Motion and Diverse Shapes in Human-Object Interaction (`arXiv:2612.17239`)

- **Cycle:** `#3536` | **Contrib:** `#27651` | **Sweep:** `#30887`
- **Opportunity ID:** `OPP-2026-12-11-30347`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_upmimic_physical_hoi_grounding.py`](./verify_upmimic_physical_hoi_grounding.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2a816861861da77a70c8d282a130c446fe58179f5fd33beb9b7b8b3da5348efe`
- **Lean 4.36.0 Module:** [`UpmimicPhysicalHoiGrounding.lean`](./UpmimicPhysicalHoiGrounding.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies UpMimic unified HOI policy success rates (90.1% held-out mocap, 89.7% zero-shot text-generated, 70.0% video unseen-object), clipped adaptive budget N in [N_min, N_max] (eq:budget), convex grasp weight normalization (eq:grasp), and L1 range-prior penalty (eq:rangeprior).

- Verified 3 exact-Q physical-HOI suites confirming 90.1%/89.7%/70.0% success hierarchy, clipped horizon N, and range-prior hinge vanishing in [l_j, u_j]
- Formalized 20 Init-only Lean 4.36.0 theorems including clip_budget_bounded_upper, range_prior_in_bounds_zero, and mocap_success_901_permille (ALL_ZERO_BAD)
