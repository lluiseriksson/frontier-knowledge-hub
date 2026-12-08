# Sweep #20621 — FootAnchor: Gait-Grounded Metric Scale Refinement for Online 3D Mesh Recovery (`arXiv:2612.11369`, Cycle #2169)

- **Date:** 2026-12-08
- **Paper:** *FootAnchor: Gait-Grounded Metric Scale Refinement for Online 3D Mesh Recovery*, `arXiv:2612.11369` (`Online 3D Mesh Recovery & Metric Depth Anchoring (cs.CV)`)
- **Contribution:** [#18835 — `contributions/2026-12-08_footanchor_mesh_scale_transform/NOTE.md`](../contributions/2026-12-08_footanchor_mesh_scale_transform/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20651` | **Verifier SHA-256:** `274a62b6bb14423ddcae21d6e55e7e98884a6678638c354f717b0d580bf43b65`
- **Verification:** **CLEAN PASS** — `python -W error verify_footanchor_mesh_scale_transform.py` -> `CHECKS=2`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FootAnchorMeshScaleTransform.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 2 exact-Q SO(3) Pythagorean rigid mesh frames preserving pairwise Euclidean vertex distances and metric scale ratio
- Formalized 20 Init-only Lean 4.36.0 theorems including camCoord_diff_cancel, rotDiff2_even_vec, and partQuery_mono_theta (ALL_ZERO_BAD)
