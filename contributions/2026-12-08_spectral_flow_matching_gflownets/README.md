# Research Pack: arXiv:2612.11033 (`SpectralFlowMatchingGflownets`)

- **Paper:** `arXiv:2612.11033` (`cs.LG`)
- **Title:** Spectral Flow Matching: Stabilizing Stochastic GFlowNets via Frequency-Domain Regularization
- **Authors:** Nadhir Hassen, Johan Verjans
- **Sweep / Cycle:** `SW=19931` / `Cycle #1924` / `OPP-2026-12-08-19961`

## Summary of Exact-Q & Constructive Lean Content
We formalize the spectral isometry and autocorrelation-power identities at the foundation of Spectral Flow Matching for stochastic GFlowNets: exact discrete Fourier transform Parseval / Plancherel energy conservation $\sum_{k=0}^{T-1} |\widehat{\delta}_k|^2 = T \sum_{t=0}^{T-1} |\delta_t|^2$ and the Wiener-Khinchin cyclic convolution identity $S_f[k] = \sum_{\tau=0}^{T-1} R_{ff}[\tau] \omega^{-k\tau} = |\widehat{f}[k]|^2$ verified exactly in $\mathbb{Q}$ and $\mathbb{Q}[i]$ ($T = 2, 4$), cyclic shift invariance of power spectra, RFF variance reduction scaling $\frac{1}{D}$, and Bellman spectral Lipschitz stability in pure-stdlib exact `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_spectral_flow_matching_gflownets.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/SpectralFlowMatchingGflownets.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
