# Sweep #23156 — Depth formulas and monotonicity for powers of edge and complementary edge ideals (`arXiv:2612.10682`, Cycle #2480)

- **Date:** 2026-12-09
- **Paper:** *Depth formulas and monotonicity for powers of edge and complementary edge ideals*, `arXiv:2612.10682` (`Commutative Algebra & Complementary Edge Ideal Depths (math.AC)`)
- **Contribution:** [#20985 — `contributions/2026-12-09_complementary_edge_depth/NOTE.md`](../contributions/2026-12-09_complementary_edge_depth/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22682` | **Verifier SHA-256:** `cea2931a20adad20d2d4092b1affdee9beeb4cd6ce240428344a4d1f83d3e8b3`
- **Verification:** **CLEAN PASS** — `python -W error verify_complementary_edge_depth.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ComplementaryEdgeDepth.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact complementary edge ideal depth sequences, dstab C(G) threshold stabilization, and edge ideal monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including comp_depth_antitone_q, comp_depth_stabilizes, and dstab_threshold_iff (ALL_ZERO_BAD)
