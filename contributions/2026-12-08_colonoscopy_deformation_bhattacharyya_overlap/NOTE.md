# Surface-Structured Deformation Graphs for Dynamic 3D Gaussian Splatting in Colonoscopy (`arXiv:2612.11546`)

- **Cycle:** `#2049` | **Contrib:** `#18560` | **Sweep:** `#20056`
- **Opportunity ID:** `OPP-2026-12-08-20086`
- **Domain:** `Dynamic 3DGS Deformation & Bhattacharyya Metrics (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_colonoscopy_deformation_bhattacharyya_overlap.py`](./verify_colonoscopy_deformation_bhattacharyya_overlap.py) — `CHECKS=14`, `OVERALL: ALL PASS`, `CERT_SHA256=244a8299f5463ed0c4f1daadcdb3aee39ef755e0422cb33c0a5b46d0a4a964fc`
- **Lean 4.36.0 Module:** [`lean/ColonoscopyDeformationBhattacharyyaOverlap.lean`](./lean/ColonoscopyDeformationBhattacharyyaOverlap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Bhattacharyya support overlap s_ij in [0, 1], strictly positive regularized edge stiffness h_ij in [eps_s, 1], and volume-rendered depth enclosure.

- Verified 14 exact-Q Bhattacharyya discrete supports, anisotropic stiffness metrics, and front-to-back transmittance depth enclosures
- Formalized 20 Init-only Lean 4.36.0 theorems including hScale_at_one, hScale_pos, and anisoSq_ge_iso (ALL_ZERO_BAD)
