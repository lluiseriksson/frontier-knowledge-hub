# Sweep #19915 — Shape optimisation of the least-modulus transmission eigenvalue (`arXiv:2612.11120`, Cycle #1908)

- **Date:** 2026-12-08
- **Paper:** *Shape optimisation of the least-modulus transmission eigenvalue*, `arXiv:2612.11120` (`Spectral Theory & Shape Optimization (math-ph)`)
- **Contribution:** [#18419 — `contributions/2026-12-08_transmission_eigenvalue_shape_opt/NOTE.md`](../contributions/2026-12-08_transmission_eigenvalue_shape_opt/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19945` | **Verifier SHA-256:** `538c2218ea7b95105760bb879aef5e15e3eb0a6e3c15a9d73c5a17d90c463281`
- **Verification:** **CLEAN PASS** — `python -W error verify_transmission_eigenvalue_shape_opt.py` -> `CHECKS=52`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TransmissionEigenvalueShapeOpt.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q variational quadratic roots r_-(u), crossing negativity q(t_mid) < 0, dilation invariant A * rho(Omega,n), and Fourier variance > 13/A^2
- Formalized 20 Init-only Lean 4.36.0 theorems for Vieta discriminant square identity, cubic resonance scale separation k < k^3, and dilation invariance (ALL_ZERO_BAD)
