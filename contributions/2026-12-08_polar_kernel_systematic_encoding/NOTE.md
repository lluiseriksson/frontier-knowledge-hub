# Systematic Polar Coding and Mod-r Bombe Polarization via Kronecker Kernels (`arXiv:2612.11412`)

- **Cycle:** `#1864` | **Contrib:** `#18375` | **Sweep:** `#19871`
- **Opportunity ID:** `OPP-2026-12-08-19901`
- **Domain:** `Channel Polarization & Coding Theory (cs.IT)`
- **Python Verifier (`-W error`):** [`verify_polar_kernel_systematic_encoding.py`](./verify_polar_kernel_systematic_encoding.py) — `CHECKS=25`, `OVERALL: ALL PASS`, `CERT_SHA256=58b6fb94d124cfef318c0ae39289454b4c01fb5f0a2fe66f243dc291c3d9b11c`
- **Lean 4.36.0 Module:** [`lean/PolarKernelSystematicEncoding.lean`](./lean/PolarKernelSystematicEncoding.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves involutive Kronecker kernel F^{otimes n}^2 = I_N (mod 2), systematic submatrix encoding x_I = u_I G_{II} + u_F G_{FI}, and mod-r period G_{N_r}^r = I_N.

- Verified exact Kronecker kernel F^{otimes n} involutions for N=2,4,8,16, det(G_N)=1 unitriangularity, exact systematic N=8 encode/decode, and mod-r periods r=2,3,5,7
- Formalized 20 Init-only Lean 4.36.0 theorems for Arikan involution modulo 2, Kronecker doubling N=2^n, systematic partition balances, and mod-r periodicity (ALL_ZERO_BAD)
