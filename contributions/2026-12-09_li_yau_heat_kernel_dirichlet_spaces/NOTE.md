# Li-Yau inequalities for heat kernels on Dirichlet spaces (`arXiv:2612.09973`)

- **Cycle:** `#2748` | **Contrib:** `#22768` | **Sweep:** `#25204`
- **Opportunity ID:** `OPP-2026-12-09-25109`
- **Domain:** `Analysis of PDEs & Probability, Heat Kernel Li-Yau Inequalities (math.AP, math.PR)`
- **Python Verifier (`-W error`):** [`verify_li_yau_heat_kernel.py`](./verify_li_yau_heat_kernel.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=985de87ff423497cca9bd9c5900d63014f4ad31de3d9a2de65d9bd48433a8f67`
- **Lean 4.36.0 Module:** [`lean/LiYauHeatKernelDirichlet.lean`](./lean/LiYauHeatKernelDirichlet.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Euclidean Gaussian heat-kernel equality |nabla log p_t|^2 - d_t log p_t = n/(2t), curved delta/Lambda/A hierarchy, and intrinsic metric telescoping.

- Verified 3 exact-Q suites covering 9 Euclidean heat kernel nodes, curved Li-Yau monotonicity, and intrinsic Dirichlet distance witnesses
- Formalized 20 Init-only Lean 4.36.0 theorems including gaussian_li_yau_exact_cancellation, curvedLYRHS_monotone_delta, and intrinsicStep_telescope (ALL_ZERO_BAD)
