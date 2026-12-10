# Sweep #28281 — ET-IEU: Entropy-Tempered Intrinsic Expert Uncertainty for Routing in Mixture-of-Experts Language Models (`arXiv:2612.08911`, Cycle #3155)

- **Date:** 2026-12-10
- **Paper:** *ET-IEU: Entropy-Tempered Intrinsic Expert Uncertainty for Routing in Mixture-of-Experts Language Models*, `arXiv:2612.08911` (`Artificial Intelligence (cs.AI)`)
- **Contribution:** [#25410 — `contributions/2026-12-10_moe_jvp_uncertainty/NOTE.md`](../contributions/2026-12-10_moe_jvp_uncertainty/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28186` | **Verifier SHA-256:** `78ebc0011485900bacc1521ab4477805ccc275b1849aa176b5e7c12da8ddf284`
- **Verification:** **CLEAN PASS** — `python -W error verify_moe_jvp_uncertainty.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MoeJvpUncertainty.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q MoE-routing suites confirming SwiGLU dual-number JVP identity, simplex-weighted expert variance convexity, and scale invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including silu_jvp_dual_product, bilayer_jvp_linear_scale, and jensen_symmetric_gap_nonneg (ALL_ZERO_BAD)
