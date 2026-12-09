# ManyUp: Multi-View Any Feature Upsampling (`arXiv:2612.10935`)

- **Cycle:** `#2354` | **Contrib:** `#20090` | **Sweep:** `#22141`
- **Opportunity ID:** `OPP-2026-12-09-22171`
- **Domain:** `Multi-View Feature Upsampling & Scale-Normalized Consistency (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_manyup_multiview_consistency.py`](./verify_manyup_multiview_consistency.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5ae16c73334ac28381c918bcce255cf6b20f7ce562049d30db7fc08ce2fa6d7a`
- **Lean 4.36.0 Module:** [`lean/ManyUpMultiViewConsistency.lean`](./lean/ManyUpMultiViewConsistency.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ManyUp 3D-neighborhood convex attention fusion enclosure, positive range margin rMax - rMin + eps >= eps, and Lagrange-certified scale-normalized cosine defect.

- Verified 3 exact-Q multi-view convex attention hull, Lagrange cosine-defect, and weighted centroid enclosure checks
- Formalized 20 Init-only Lean 4.36.0 theorems including attnMix2_ge_min, cosDefectScaled_eq, and featL2Sq2_scale (ALL_ZERO_BAD)
