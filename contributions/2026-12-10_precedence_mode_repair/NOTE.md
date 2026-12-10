# PAMR: Precedence-Aware Mode Repair for Multimodal Trajectory Forecasting (`arXiv:2612.09020`)

- **Cycle:** `#3111` | **Contrib:** `#25001` | **Sweep:** `#27792`
- **Opportunity ID:** `OPP-2026-12-10-27697`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_precedence_mode_repair.py`](./verify_precedence_mode_repair.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ee9f7ae9435afc324e9f6ab7d97e0643fe5ba72e31e9faef9e32511e011dd9e6`
- **Lean 4.36.0 Module:** [`PrecedenceModeRepair.lean`](./PrecedenceModeRepair.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies margin-gated precedence relation mutual exclusivity & transitivity eq:precedence, monotone time-warping knot anchors eq:warp_anchors, and PAMR filter compatibility eq:metrics.

- Verified 3 exact-Q trajectory-precedence suites confirming margin antisymmetry, positive warp-knot increments reaching T-1, and zero best-winner conflict after mode filtering
- Formalized 20 Init-only Lean 4.36.0 theorems including precedence_mutual_exclusion, precedence_transitive, and tie_margin_upper (ALL_ZERO_BAD)
