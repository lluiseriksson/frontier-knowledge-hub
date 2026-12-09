# Sweep #23734 — Regularity of Exact Special Lagrangians near Stable Cylindrical Cones (`arXiv:2612.10329`, Cycle #2613)

- **Date:** 2026-12-09
- **Paper:** *Regularity of Exact Special Lagrangians near Stable Cylindrical Cones*, `arXiv:2612.10329` (`Differential Geometry & Special Lagrangians (math.DG)`)
- **Contribution:** [#21503 — `contributions/2026-12-09_cylindrical_slag_stability_spec/NOTE.md`](../contributions/2026-12-09_cylindrical_slag_stability_spec/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23639` | **Verifier SHA-256:** `ce84ac855427a34a1a1f169031faa93f74c6f41232f4a6c9c6497ba9cff7f8b8`
- **Verification:** **CLEAN PASS** — `python -W error verify_cylindrical_slag_stability_spec.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CylindricalSlagStabilitySpec.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q cylindrical ambient dimension split & spectral gap, calibrated gradient norm 4*(169/100)=169/25, and (24,7,25) SO(2) perturbation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including eig_lt_upper, grad_beta_norm_relation, and frobenius_so2_identity (ALL_ZERO_BAD)
