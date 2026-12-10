# Sweep #27251 — Mean-Field Error Bounds for Random Batch Particle Systems with Mollified Coulomb-Type Forces (`arXiv:2612.09293`, Cycle #3015)

- **Date:** 2026-12-10
- **Paper:** *Mean-Field Error Bounds for Random Batch Particle Systems with Mollified Coulomb-Type Forces*, `arXiv:2612.09293` (`Probability, PDEs & Numerical Analysis (math.PR; math.AP; math.NA)`)
- **Contribution:** [#24530 — `contributions/2026-12-10_mollified_coulomb_rbm/NOTE.md`](../contributions/2026-12-10_mollified_coulomb_rbm/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27156` | **Verifier SHA-256:** `ed522f670e48080ea02612ef4878c8fb15dba6abd7a49365a9a36dc8e6a3d811`
- **Verification:** **CLEAN PASS** — `python -W error verify_mollified_coulomb.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MollifiedCoulombRBM.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q/combinatorial suites over C(7,3)=35 batch partitions, zero net pairwise antisymmetric force, and occupation excess thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems including three_particle_momentum_zero, batch_weight_unbiased_cleared, and occ_threshold_exceeds_mean (ALL_ZERO_BAD)
