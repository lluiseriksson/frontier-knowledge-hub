# Sweep #25243 — Discrete log-concavity: Integrability, half-space depth, and random polytopes (`arXiv:2612.09896`, Cycle #2787)

- **Date:** 2026-12-09
- **Paper:** *Discrete log-concavity: Integrability, half-space depth, and random polytopes*, `arXiv:2612.09896` (`Metric Geometry & Probability, Discrete Log-Concavity & Half-Space Depth (math.MG, math.PR)`)
- **Contribution:** [#22807 — `contributions/2026-12-09_discrete_log_concavity_halfspace_depth/NOTE.md`](../contributions/2026-12-09_discrete_log_concavity_halfspace_depth/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25148` | **Verifier SHA-256:** `2dc3a153b502c50c95009f25bebfe05d3e8654fab0a5b51f8d0b3c727658c840`
- **Verification:** **CLEAN PASS** — `python -W error verify_discrete_log_concavity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DiscreteLogConcavityDepth.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering binomial log-concavity ratio ((k+1)(n-k+1))/(k(n-k)), piecewise convex roof domination, Tukey depth 2/3, and Jensen gap 1/4800
- Formalized 20 Init-only Lean 4.36.0 theorems including binLogConcGap_exact, quadChordGap_factor, and jensenQuadGap_factor (ALL_ZERO_BAD)
