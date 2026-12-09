# PRISM: Towards Efficient and Powerful Multivariate Time Series Modeling via Frequency-Aware Partial Mixing (`arXiv:2612.10454`)

- **Cycle:** `#2568` | **Contrib:** `#21458` | **Sweep:** `#23689`
- **Opportunity ID:** `OPP-2026-12-09-23594`
- **Domain:** `Frequency-Aware Time Series, Discrete Fourier Transform & Spectral Masking (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_prism_frequency_mask.py`](./verify_prism_frequency_mask.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=120602a821651712bcc327740a659e687a4abd48f673bf5f95c96b435d52ad08`
- **Lean 4.36.0 Module:** [`lean/PrismFrequencyMask.lean`](./lean/PrismFrequencyMask.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Z[i] T=4 DFT/IFFT Parseval energy identity sum |x[n]|^2 = (1/4) sum |F[m]|^2 = 141/16, masked energy drop, and mask normalization.

- Verified 3 exact-Q T=4 Parseval energy conservation, spectral masking dissipation, and mask normalization checks
- Formalized 20 Init-only Lean 4.36.0 theorems including dft4_f0_f2_sum, time_energy4_nonneg, and dft4_f1_norm_nonneg (ALL_ZERO_BAD)
