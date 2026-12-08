# Cycle #2103 — Video Forensic Spatiotemporal Residual Decomposition & Error Energy Bounds (`arXiv:2612.11557`)

- **Paper:** Aref Azizpour, Tai D. Nguyen, Matthew C. Stamm, *Video Forensic Self-Descriptions: Leveraging Temporally Distributed Forensic Microstructures for Zero-Shot Detection of AI-Generated Videos*, [`arXiv:2612.11557`](https://arxiv.org/abs/2612.11557) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_video_forensic_residual_bounds.py`](./verify_video_forensic_residual_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/VideoForensicResidualBounds.lean`](./lean/VideoForensicResidualBounds.lean)

## Verified Core Results
1. **Intra/Optical Residual Decomposition (`eq:residual`):** Exact rational checks on `r_t^I = I_t - I_hat_t = eps_t^I + sigma_t^I` confirming zero-predictor reconstruction `r_t = sigma_t` when `eps_t = 0` (`f_I == h_I`), exact cancellation `r_t - eps_t = sigma_t`, and quadratic residual energy bound `||r_t||^2 <= 2(||eps_t||^2 + ||sigma_t||^2)`.
