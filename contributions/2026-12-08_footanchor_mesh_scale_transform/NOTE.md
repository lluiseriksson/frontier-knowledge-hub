# FootAnchor: Gait-Grounded Metric Scale Refinement for Online 3D Mesh Recovery (`arXiv:2612.11369`)

- **Cycle:** `#2169` | **Contrib:** `#18835` | **Sweep:** `#20621`
- **Opportunity ID:** `OPP-2026-12-08-20651`
- **Domain:** `Online 3D Mesh Recovery & Metric Depth Anchoring (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_footanchor_mesh_scale_transform.py`](./verify_footanchor_mesh_scale_transform.py) — `CHECKS=2`, `OVERALL: ALL PASS`, `CERT_SHA256=274a62b6bb14423ddcae21d6e55e7e98884a6678638c354f717b0d580bf43b65`
- **Lean 4.36.0 Module:** [`lean/FootAnchorMeshScaleTransform.lean`](./lean/FootAnchorMeshScaleTransform.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rigid camera-to-world mesh transformation translation invariance and exact Pythagorean rotation isometry across vertex pairs.

- Verified 2 exact-Q SO(3) Pythagorean rigid mesh frames preserving pairwise Euclidean vertex distances and metric scale ratio
- Formalized 20 Init-only Lean 4.36.0 theorems including camCoord_diff_cancel, rotDiff2_even_vec, and partQuery_mono_theta (ALL_ZERO_BAD)
