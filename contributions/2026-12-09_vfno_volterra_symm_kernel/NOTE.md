# VFNO: A Tensorized Volterra-Fourier Framework for Nonlinear Neural Operator Learning (`arXiv:2612.11041`)

- **Cycle:** `#2310` | **Contrib:** `#19656` | **Sweep:** `#21652`
- **Opportunity ID:** `OPP-2026-12-09-21682`
- **Domain:** `Nonlinear Neural Operators & Volterra Kernels (cs.LG, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_vfno_volterra_symm_kernel.py`](./verify_vfno_volterra_symm_kernel.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6fa80aaba4475e153dd842fb8cbf8d2652114e2fdaeda1c7b35f2cd8d5718844`
- **Lean 4.36.0 Module:** [`lean/VfnoVolterraSymmKernel.lean`](./lean/VfnoVolterraSymmKernel.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Volterra bilinear kernel symmetrization invariance 2*Q(H,v) = Q(H+H^T,v) and skew-part annihilation Q(H-H^T,v) = 0.

- Verified 3 exact-Q Volterra bilinear evaluations confirming full kernel symmetrization invariance and zero skew contribution
- Formalized 20 Init-only Lean 4.36.0 theorems including voltSymDouble_eq_twice, voltSkewDouble_zero, and voltForm_rank1_nonneg (ALL_ZERO_BAD)
