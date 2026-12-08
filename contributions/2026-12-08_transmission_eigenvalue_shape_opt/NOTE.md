# Shape optimisation of the least-modulus transmission eigenvalue (`arXiv:2612.11120`)

- **Cycle:** `#1908` | **Contrib:** `#18419` | **Sweep:** `#19915`
- **Opportunity ID:** `OPP-2026-12-08-19945`
- **Domain:** `Spectral Theory & Shape Optimization (math-ph)`
- **Python Verifier (`-W error`):** [`verify_transmission_eigenvalue_shape_opt.py`](./verify_transmission_eigenvalue_shape_opt.py) — `CHECKS=52`, `OVERALL: ALL PASS`, `CERT_SHA256=538c2218ea7b95105760bb879aef5e15e3eb0a6e3c15a9d73c5a17d90c463281`
- **Lean 4.36.0 Module:** [`lean/TransmissionEigenvalueShapeOpt.lean`](./lean/TransmissionEigenvalueShapeOpt.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes sharp contrast transition n_c > 5.281738 for ball optimality, quantitative H^{1/2} and resonance |n-N|^{1/3} stability, explicit ellipse failures rho(E,N) < 15*alpha/16, and Fourier-variance bounds.

- Verified exact Q variational quadratic roots r_-(u), crossing negativity q(t_mid) < 0, dilation invariant A * rho(Omega,n), and Fourier variance > 13/A^2
- Formalized 20 Init-only Lean 4.36.0 theorems for Vieta discriminant square identity, cubic resonance scale separation k < k^3, and dilation invariance (ALL_ZERO_BAD)
