# Sweep #23137 — Finite-size capillarity and bridge stability in patterned slits with laterally shifted walls (`arXiv:2612.10716`, Cycle #2461)

- **Date:** 2026-12-09
- **Paper:** *Finite-size capillarity and bridge stability in patterned slits with laterally shifted walls*, `arXiv:2612.10716` (`Capillarity Wetting & Shifted-Slit Triple-Line Geometry (cond-mat.soft)`)
- **Contribution:** [#20966 — `contributions/2026-12-09_capillary_bridge_triple_line/NOTE.md`](../contributions/2026-12-09_capillary_bridge_triple_line/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22663` | **Verifier SHA-256:** `f38f276bd7fa7bb8f27af2a2c04bad14354f2fd482a6991e8c87576c09e142d3`
- **Verification:** **CLEAN PASS** — `python -W error verify_capillary_bridge_triple_line.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CapillaryBridgeTripleLine.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q rational-angle triple-line continuity, shifted slit linear branch decay, and capillary force balance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including triple_intersect_branch1, branch2_monotone_dec, and symmetry_neg_shift (ALL_ZERO_BAD)
