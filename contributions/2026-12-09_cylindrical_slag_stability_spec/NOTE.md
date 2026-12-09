# Regularity of Exact Special Lagrangians near Stable Cylindrical Cones (`arXiv:2612.10329`)

- **Cycle:** `#2613` | **Contrib:** `#21503` | **Sweep:** `#23734`
- **Opportunity ID:** `OPP-2026-12-09-23639`
- **Domain:** `Differential Geometry & Special Lagrangians (math.DG)`
- **Python Verifier (`-W error`):** [`verify_cylindrical_slag_stability_spec.py`](./verify_cylindrical_slag_stability_spec.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ce84ac855427a34a1a1f169031faa93f74c6f41232f4a6c9c6497ba9cff7f8b8`
- **Lean 4.36.0 Module:** [`lean/CylindricalSlagStabilitySpec.lean`](./lean/CylindricalSlagStabilitySpec.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies cylindrical stability spectral gap 2*m - (m - 1) = m + 1 > 0, gradient identity 4*|grad^N beta|^2 = |X^perp|^2, and SO(2) Frobenius gap.

- Verified 3 exact-Q cylindrical ambient dimension split & spectral gap, calibrated gradient norm 4*(169/100)=169/25, and (24,7,25) SO(2) perturbation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including eig_lt_upper, grad_beta_norm_relation, and frobenius_so2_identity (ALL_ZERO_BAD)
