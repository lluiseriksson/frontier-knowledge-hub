# Sweep #20616 — PhysConSR: Learning Fast Differentiable Physically-Informed Continuous Medical Super-Resolution via 2D Gaussians (`arXiv:2612.11417`, Cycle #2164)

- **Date:** 2026-12-08
- **Paper:** *PhysConSR: Learning Fast Differentiable Physically-Informed Continuous Medical Super-Resolution via 2D Gaussians*, `arXiv:2612.11417` (`Continuous Medical Super-Resolution & 2D Gaussian Kernels (cs.CV, cs.AI)`)
- **Contribution:** [#18830 — `contributions/2026-12-08_physconsr_gaussian_fourier_kernel/NOTE.md`](../contributions/2026-12-08_physconsr_gaussian_fourier_kernel/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20646` | **Verifier SHA-256:** `c139895633af61b84eff04f7748034ad2891c3da98633a1a61ec4b9f33508402`
- **Verification:** **CLEAN PASS** — `python -W error verify_physconsr_gaussian_fourier_kernel.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PhysconsrGaussianFourierKernel.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q binary k-space projection masks and positive-definite 2D covariance quadratic forms
- Formalized 20 Init-only Lean 4.36.0 theorems including kObs_add_sig, diagQuad2_even, and diagQuad2_scale_s (ALL_ZERO_BAD)
