# Sweep #19871 — Systematic Polar Coding and Mod-r Bombe Polarization via Kronecker Kernels (`arXiv:2612.11412`, Cycle #1864)

- **Date:** 2026-12-08
- **Paper:** *Systematic Polar Coding and Mod-r Bombe Polarization via Kronecker Kernels*, `arXiv:2612.11412` (`Channel Polarization & Coding Theory (cs.IT)`)
- **Contribution:** [#18375 — `contributions/2026-12-08_polar_kernel_systematic_encoding/NOTE.md`](../contributions/2026-12-08_polar_kernel_systematic_encoding/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19901` | **Verifier SHA-256:** `58b6fb94d124cfef318c0ae39289454b4c01fb5f0a2fe66f243dc291c3d9b11c`
- **Verification:** **CLEAN PASS** — `python -W error verify_polar_kernel_systematic_encoding.py` -> `CHECKS=25`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PolarKernelSystematicEncoding.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Kronecker kernel F^{otimes n} involutions for N=2,4,8,16, det(G_N)=1 unitriangularity, exact systematic N=8 encode/decode, and mod-r periods r=2,3,5,7
- Formalized 20 Init-only Lean 4.36.0 theorems for Arikan involution modulo 2, Kronecker doubling N=2^n, systematic partition balances, and mod-r periodicity (ALL_ZERO_BAD)
