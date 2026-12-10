# Discrete log-concavity: Integrability, half-space depth, and random polytopes (`arXiv:2612.09896`)

- **Cycle:** `#2787` | **Contrib:** `#22807` | **Sweep:** `#25243`
- **Opportunity ID:** `OPP-2026-12-09-25148`
- **Domain:** `Metric Geometry & Probability, Discrete Log-Concavity & Half-Space Depth (math.MG, math.PR)`
- **Python Verifier (`-W error`):** [`verify_discrete_log_concavity.py`](./verify_discrete_log_concavity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2dc3a153b502c50c95009f25bebfe05d3e8654fab0a5b51f8d0b3c727658c840`
- **Lean 4.36.0 Module:** [`lean/DiscreteLogConcavityDepth.lean`](./lean/DiscreteLogConcavityDepth.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies binomial log-concavity ratios ([16/7, 7/4, 8/5]), affine roof envelope domination, Tukey depth (2/3), and Jensen quadratic gaps (1/4800).

- Verified 3 exact-Q suites covering binomial log-concavity ratio ((k+1)(n-k+1))/(k(n-k)), piecewise convex roof domination, Tukey depth 2/3, and Jensen gap 1/4800
- Formalized 20 Init-only Lean 4.36.0 theorems including binLogConcGap_exact, quadChordGap_factor, and jensenQuadGap_factor (ALL_ZERO_BAD)
