# Sweep #22141 — ManyUp: Multi-View Any Feature Upsampling (`arXiv:2612.10935`, Cycle #2354)

- **Date:** 2026-12-09
- **Paper:** *ManyUp: Multi-View Any Feature Upsampling*, `arXiv:2612.10935` (`Multi-View Feature Upsampling & Scale-Normalized Consistency (cs.CV)`)
- **Contribution:** [#20090 — `contributions/2026-12-09_manyup_multiview_consistency/NOTE.md`](../contributions/2026-12-09_manyup_multiview_consistency/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22171` | **Verifier SHA-256:** `5ae16c73334ac28381c918bcce255cf6b20f7ce562049d30db7fc08ce2fa6d7a`
- **Verification:** **CLEAN PASS** — `python -W error verify_manyup_multiview_consistency.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ManyUpMultiViewConsistency.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q multi-view convex attention hull, Lagrange cosine-defect, and weighted centroid enclosure checks
- Formalized 20 Init-only Lean 4.36.0 theorems including attnMix2_ge_min, cosDefectScaled_eq, and featL2Sq2_scale (ALL_ZERO_BAD)
