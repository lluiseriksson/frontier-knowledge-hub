# Do Generators Think in Pixels? Locating Reasoning in Image and Video Generators (`arXiv:2612.17285`)

- **Cycle:** `#3498` | **Contrib:** `#27253` | **Sweep:** `#30404`
- **Opportunity ID:** `OPP-2026-12-11-30309`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV); Artificial Intelligence (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_pixelprobe_visual_reasoning.py`](./verify_pixelprobe_visual_reasoning.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=aa6bcf80418a93579ec779cfc02936b3df6e160771178d29fce30ed001200b2b`
- **Lean 4.36.0 Module:** [`PixelProbeVisualReasoning.lean`](./PixelProbeVisualReasoning.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies PixelProbe 1,800-problem / 10-benchmark / 3-view (5,400 eval) decomposition, text-vs-pixel reasoning decoupling (28% correct numeric thinking trace vs 0% drawn vs 98% rewritten instruction rendering), and conjunctive Pr(solve and draw) <= min(know, draw) contingency bounds.

- Verified 3 exact-Q PixelProbe suites confirming 1,800-item / 5,400-eval partitioning, 28% vs 0% vs 98% text-to-image decoupling, and contingency bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including pixelprobe_1800_problems, total_evaluations_5400, and conjunctive_solve_le_draw (ALL_ZERO_BAD)
