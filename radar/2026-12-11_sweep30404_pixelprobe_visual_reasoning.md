# Sweep #30404 — Do Generators Think in Pixels? Locating Reasoning in Image and Video Generators (`arXiv:2612.17285`, Cycle #3498)

- **Date:** 2026-12-11
- **Paper:** *Do Generators Think in Pixels? Locating Reasoning in Image and Video Generators*, `arXiv:2612.17285` (`Computer Vision and Pattern Recognition (cs.CV); Artificial Intelligence (cs.AI)`)
- **Contribution:** [#27253 — `contributions/2026-12-11_pixelprobe_visual_reasoning/NOTE.md`](../contributions/2026-12-11_pixelprobe_visual_reasoning/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30309` | **Verifier SHA-256:** `aa6bcf80418a93579ec779cfc02936b3df6e160771178d29fce30ed001200b2b`
- **Verification:** **CLEAN PASS** — `python -W error verify_pixelprobe_visual_reasoning.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PixelProbeVisualReasoning.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q PixelProbe suites confirming 1,800-item / 5,400-eval partitioning, 28% vs 0% vs 98% text-to-image decoupling, and contingency bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including pixelprobe_1800_problems, total_evaluations_5400, and conjunctive_solve_le_draw (ALL_ZERO_BAD)
