# Enhanced dissipation of the sheared magnetic field for the two-dimensional MHD equations (`arXiv:2612.10426`)

- **Cycle:** `#2581` | **Contrib:** `#21471` | **Sweep:** `#23702`
- **Opportunity ID:** `OPP-2026-12-09-23607`
- **Domain:** `Magnetohydrodynamics, Enhanced Dissipation & Sheared Magnetic Fields (math.AP)`
- **Python Verifier (`-W error`):** [`verify_sheared_mhd_enhanced_diss.py`](./verify_sheared_mhd_enhanced_diss.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b0bc275f2f77a5fe21d25015ae1e142a1c850b751360ddaca05270cfc0c14698`
- **Lean 4.36.0 Module:** [`lean/ShearedMhdEnhancedDiss.lean`](./lean/ShearedMhdEnhancedDiss.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies parallel Lorentz cross-coupling cancellation, torus zero-mean Pythagoras decomposition, and split vs unsplit Sobolev regularity bounds.

- Verified 3 exact-Q parallel Lorentz cancellation, Fourier torus Pythagoras, and Sobolev index threshold checks
- Formalized 20 Init-only Lean 4.36.0 theorems including parallel_lorentz_exchange_zero, mhd_energy_nonneg, and enhanced_diss_nonpos (ALL_ZERO_BAD)
