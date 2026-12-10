# Sweep #27819 — Non-Commutative Crepant Resolutions of Toric Compound Du Val Singularities (`arXiv:2612.08947`, Cycle #3138)

- **Date:** 2026-12-10
- **Paper:** *Non-Commutative Crepant Resolutions of Toric Compound Du Val Singularities*, `arXiv:2612.08947` (`Algebraic Geometry / Commutative Algebra / Rep Theory (math.AG; math.AC; math.RT)`)
- **Contribution:** [#25028 — `contributions/2026-12-10_toric_cdv_nccr/NOTE.md`](../contributions/2026-12-10_toric_cdv_nccr/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27724` | **Verifier SHA-256:** `22b2460c3a88d683e33948395d85172de76949e3beb6286822b96802d1e49583`
- **Verification:** **CLEAN PASS** — `python -W error verify_toric_cdv_nccr.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ToricCdvNccr.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact toric-quiver combinatorial suites confirming permutation-invariant transition counts S+/S-/H+/H-, saturated divisor class kernel, and p*q tilting lattice blocks
- Formalized 20 Init-only Lean 4.36.0 theorems including class_group_relation_kernel, cyclic_transition_balance, and initial_sequence_signed_sum (ALL_ZERO_BAD)
