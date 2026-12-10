# Sweep #28370 — Differential algebra and rational torsion points on abelian varieties (`arXiv:2612.08671`, Cycle #3244)

- **Date:** 2026-12-10
- **Paper:** *Differential algebra and rational torsion points on abelian varieties*, `arXiv:2612.08671` (`Algebraic Geometry / Logic / Number Theory (math.AG; math.LO; math.NT)`)
- **Contribution:** [#25499 — `contributions/2026-12-10_abelian_torsion_diff_alg/NOTE.md`](../contributions/2026-12-10_abelian_torsion_diff_alg/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28275` | **Verifier SHA-256:** `9c4107c9cc71bb9ba1ffbe18279ae8f90b7057dc5a1f574f6516701223b6129f`
- **Verification:** **CLEAN PASS** — `python -W error verify_abelian_torsion_diff_alg.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AbelianTorsionDiffAlg.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q differential-algebraic suites confirming quotient exponent bounds across g <= 5, Wronskian independence/dependence determinants, and scaling factor 12 with height-degree product 5184
- Formalized 20 Init-only Lean 4.36.0 theorems including mixed_volume_scaling_pos, zero_trace_quotient_dim, and linear_dependence_wronskian_zero (ALL_ZERO_BAD)
