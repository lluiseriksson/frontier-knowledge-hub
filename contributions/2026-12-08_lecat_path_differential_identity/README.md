# Cycle #2134 — LECAT Path Differential Product Rule & Gated Residual (`arXiv:2612.11457`)

- **Paper:** Pratyush Uppuluri, Naman Saxena, Shubhankar Jape, Zubin Jacob, Vaneet Aggarwal, *LECAT: Latent Error Correction for Atmospheric Turbulence Video Restoration*, [`arXiv:2612.11457`](https://arxiv.org/abs/2612.11457) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_lecat_path_differential_identity.py`](./verify_lecat_path_differential_identity.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/LecatPathDifferentialIdentity.lean`](./lean/LecatPathDifferentialIdentity.lean)

## Verified Core Results
1. **Discrete Training-Path Differential Identity (`eq:training_path_differential`):** Exact rational checks on blended interpolation $Y(U, C, \lambda) = U + \lambda(C - U)$, proving exact finite difference $\Delta Y = \mathrm{d}U + \lambda(\mathrm{d}C - \mathrm{d}U) + (C - U)\mathrm{d}\lambda + \mathrm{d}\lambda(\mathrm{d}C - \mathrm{d}U)$ with exact second-order term cancellation!
2. **Latent Gated Error Correction & Affine Modulation (`eq:latent_update`, `04_problem_method_ca2.tex`):** Exact check on $h' = h + \alpha g \Delta h$ identity at zero step and monotone residual bounds.
