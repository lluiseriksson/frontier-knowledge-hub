# Mean-Field Error Bounds for Random Batch Particle Systems with Mollified Coulomb-Type Forces (`arXiv:2612.09293`)

- **Cycle:** `#3015` | **Contrib:** `#24530` | **Sweep:** `#27251`
- **Opportunity ID:** `OPP-2026-12-10-27156`
- **Domain:** `Probability, PDEs & Numerical Analysis (math.PR; math.AP; math.NA)`
- **Python Verifier (`-W error`):** [`verify_mollified_coulomb.py`](./verify_mollified_coulomb.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ed522f670e48080ea02612ef4878c8fb15dba6abd7a49365a9a36dc8e6a3d811`
- **Lean 4.36.0 Module:** [`MollifiedCoulombRBM.lean`](./MollifiedCoulombRBM.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies random batch weight row-sum = 1 and unbiasedness E[w_{ij}] = 1/(N-1) eq:Q / eq:rbm, antisymmetric Coulomb-type pairwise force momentum zero eq:force, and partner occupation tail positivity eq:occexact.

- Verified 3 exact-Q/combinatorial suites over C(7,3)=35 batch partitions, zero net pairwise antisymmetric force, and occupation excess thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems including three_particle_momentum_zero, batch_weight_unbiased_cleared, and occ_threshold_exceeds_mean (ALL_ZERO_BAD)
