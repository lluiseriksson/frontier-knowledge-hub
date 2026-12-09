# Finite-size capillarity and bridge stability in patterned slits with laterally shifted walls (`arXiv:2612.10716`)

- **Cycle:** `#2461` | **Contrib:** `#20966` | **Sweep:** `#23137`
- **Opportunity ID:** `OPP-2026-12-09-22663`
- **Domain:** `Capillarity Wetting & Shifted-Slit Triple-Line Geometry (cond-mat.soft)`
- **Python Verifier (`-W error`):** [`verify_capillary_bridge_triple_line.py`](./verify_capillary_bridge_triple_line.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f38f276bd7fa7bb8f27af2a2c04bad14354f2fd482a6991e8c87576c09e142d3`
- **Lean 4.36.0 Module:** [`lean/CapillaryBridgeTripleLine.lean`](./lean/CapillaryBridgeTripleLine.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact triple-intersection bridge continuity L_1^2(delta_*) = (H sin cos)^2 = L_2(delta_*)^2, branch-2 antitone decay, and cos^2+sin^2 <= 1 bounds.

- Verified 3 exact-Q rational-angle triple-line continuity, shifted slit linear branch decay, and capillary force balance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including triple_intersect_branch1, branch2_monotone_dec, and symmetry_neg_shift (ALL_ZERO_BAD)
