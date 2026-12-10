# Sweep #28873 — Large Deviations for Heavy Tailed Observations along chaotic orbits (`arXiv:2612.08460`, Cycle #3302)

- **Date:** 2026-12-10
- **Paper:** *Large Deviations for Heavy Tailed Observations along chaotic orbits*, `arXiv:2612.08460` (`Dynamical Systems / Probability (math.DS; math.PR)`)
- **Contribution:** [#25887 — `contributions/2026-12-10_heavy_tail_chaotic_ldp/NOTE.md`](../contributions/2026-12-10_heavy_tail_chaotic_ldp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28778` | **Verifier SHA-256:** `5c6a1e6760f452634b6e6c5b895a5a5eb08b5066e380f91e0f89ca6f38f56198`
- **Verification:** **CLEAN PASS** — `python -W error verify_heavy_tail_chaotic_ldp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HeavyTailChaoticLdp.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q heavy-tailed dynamical systems suites confirming Pareto regular-variation scaling, block/limit inequalities across 3 regimes, and exit-window splits
- Formalized 20 Init-only Lean 4.36.0 theorems including pareto_cube_monotone, block_error_bound_scaled, and window_length_split (ALL_ZERO_BAD)
