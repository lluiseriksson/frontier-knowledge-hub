# Depth formulas and monotonicity for powers of edge and complementary edge ideals (`arXiv:2612.10682`)

- **Cycle:** `#2480` | **Contrib:** `#20985` | **Sweep:** `#23156`
- **Opportunity ID:** `OPP-2026-12-09-22682`
- **Domain:** `Commutative Algebra & Complementary Edge Ideal Depths (math.AC)`
- **Python Verifier (`-W error`):** [`verify_complementary_edge_depth.py`](./verify_complementary_edge_depth.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cea2931a20adad20d2d4092b1affdee9beeb4cd6ce240428344a4d1f83d3e8b3`
- **Lean 4.36.0 Module:** [`lean/ComplementaryEdgeDepth.lean`](./lean/ComplementaryEdgeDepth.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact complementary edge ideal depth max(n-1-2q, mu+c-1-q, b), monotone stabilization at floor b(G), and dstab threshold.

- Verified 3 exact complementary edge ideal depth sequences, dstab C(G) threshold stabilization, and edge ideal monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including comp_depth_antitone_q, comp_depth_stabilizes, and dstab_threshold_iff (ALL_ZERO_BAD)
