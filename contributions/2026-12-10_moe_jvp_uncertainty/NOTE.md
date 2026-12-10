# ET-IEU: Entropy-Tempered Intrinsic Expert Uncertainty for Routing in Mixture-of-Experts Language Models (`arXiv:2612.08911`)

- **Cycle:** `#3155` | **Contrib:** `#25410` | **Sweep:** `#28281`
- **Opportunity ID:** `OPP-2026-12-10-28186`
- **Domain:** `Artificial Intelligence (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_moe_jvp_uncertainty.py`](./verify_moe_jvp_uncertainty.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=78ebc0011485900bacc1521ab4477805ccc275b1849aa176b5e7c12da8ddf284`
- **Lean 4.36.0 Module:** [`MoeJvpUncertainty.lean`](./MoeJvpUncertainty.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies analytic SwiGLU/SiLU Jacobian-vector product equality with dual-number tangents eq:analytic-jvp, Top-M router simplex Jensen convexity, and shift-invariant normalized routing weights.

- Verified 3 exact-Q MoE-routing suites confirming SwiGLU dual-number JVP identity, simplex-weighted expert variance convexity, and scale invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including silu_jvp_dual_product, bilayer_jvp_linear_scale, and jensen_symmetric_gap_nonneg (ALL_ZERO_BAD)
