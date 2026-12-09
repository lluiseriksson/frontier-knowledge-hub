# GVF: XYT 3D Gaussian Video Field for Generic Video Representation and Real-Time Rendering (`arXiv:2612.11094`)

- **Cycle:** `#2286` | **Contrib:** `#19632` | **Sweep:** `#21628`
- **Opportunity ID:** `OPP-2026-12-09-21658`
- **Domain:** `3D Gaussian Video Fields & Quaternion Orthogonality (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_gvf_quat_ortho_covariance.py`](./verify_gvf_quat_ortho_covariance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cac48cf14513f5d4a6396f4a1aad39e3df5d463bc056744ad07cdc95c1f186f7`
- **Lean 4.36.0 Module:** [`lean/GvfQuatOrthoCovariance.lean`](./lean/GvfQuatOrthoCovariance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies quaternion rotation orthogonality R^T R = I, covariance trace congruence tr(R S^2 R^T) = tr(S^2), and exact Euler-Rodrigues column-norm conservation.

- Verified 3 exact-Q 3DGS quaternion rotation orthogonality and trace invariance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including q_col1_norm_conserved, q_lagrange_sum, and q_add_sub_bridge (ALL_ZERO_BAD)
