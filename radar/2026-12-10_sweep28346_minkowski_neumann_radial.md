# Sweep #28346 — Existence and sharp asymptotics of positive radial solutions to an indefinite Minkowski-curvature Neumann problem (`arXiv:2612.08736`, Cycle #3220)

- **Date:** 2026-12-10
- **Paper:** *Existence and sharp asymptotics of positive radial solutions to an indefinite Minkowski-curvature Neumann problem*, `arXiv:2612.08736` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#25475 — `contributions/2026-12-10_minkowski_neumann_radial/NOTE.md`](../contributions/2026-12-10_minkowski_neumann_radial/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28251` | **Verifier SHA-256:** `ba51fa6bf8f1d2964eb5c1b5f4c912a63ee33201aa4a0a893cf12c2c85f46d6d`
- **Verification:** **CLEAN PASS** — `python -W error verify_minkowski_neumann_radial.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MinkowskiNeumannRadial.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Minkowski PDE suites confirming balanced Neumann potential P(R)=0 with slope 1/6, zero sign-indefinite integral, and K=4 threshold
- Formalized 20 Init-only Lean 4.36.0 theorems including minkowski_gradient_sub_unit, radial_slope_bound_nonneg, and radial_integration_telescoping (ALL_ZERO_BAD)
