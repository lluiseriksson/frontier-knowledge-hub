# PhysConSR: Learning Fast Differentiable Physically-Informed Continuous Medical Super-Resolution via 2D Gaussians (`arXiv:2612.11417`)

- **Cycle:** `#2164` | **Contrib:** `#18830` | **Sweep:** `#20616`
- **Opportunity ID:** `OPP-2026-12-08-20646`
- **Domain:** `Continuous Medical Super-Resolution & 2D Gaussian Kernels (cs.CV, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_physconsr_gaussian_fourier_kernel.py`](./verify_physconsr_gaussian_fourier_kernel.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c139895633af61b84eff04f7748034ad2891c3da98633a1a61ec4b9f33508402`
- **Lean 4.36.0 Module:** [`lean/PhysconsrGaussianFourierKernel.lean`](./lean/PhysconsrGaussianFourierKernel.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies k-space undersampling mask operator y(k) = P(k)F{x}(k) + eps(k) and positive-definite 2D Gaussian Fourier exponents.

- Verified 3 exact-Q binary k-space projection masks and positive-definite 2D covariance quadratic forms
- Formalized 20 Init-only Lean 4.36.0 theorems including kObs_add_sig, diagQuad2_even, and diagQuad2_scale_s (ALL_ZERO_BAD)
