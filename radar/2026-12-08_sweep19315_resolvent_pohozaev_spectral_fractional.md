# Sweep #19315 — A Resolvent-Based Pohozaev Identity for the Spectral Fractional Laplacian (`arXiv:2612.11658`, Cycle #1753)

- **Date:** 2026-12-08
- **Paper:** *A Resolvent-Based Pohozaev Identity for the Spectral Fractional Laplacian*, `arXiv:2612.11658` (`Partial Differential Equations & Spectral Analysis (math.AP)`)
- **Contribution:** [#17924 — `contributions/2026-12-08_resolvent_pohozaev_spectral_fractional/NOTE.md`](../contributions/2026-12-08_resolvent_pohozaev_spectral_fractional/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19345` | **Verifier SHA-256:** `c3bc503067726d28eaaffbeec054dd4dcb7f73498997b03987c42f1c76649eec`
- **Verification:** **CLEAN PASS** — `python -W error verify_resolvent_pohozaev_spectral_fractional.py` -> `CHECKS=23`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ResolventPohozaevSpectralFractional.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Balakrishnan identity ||v||^2 - t<v, R_D(t) v> = sum lam_j/(lam_j+t) v_j^2, domain monotonicity, and trace Sobolev window s+1/2 < r < 3/2
- Checked exact Pohozaev critical exponent cancellation N / 2*_s - (N - 2s)/2 = 0 at 2*_s = 2N/(N - 2s) across dimensions N = 2..5
- Formalized 20 Init-only Lean 4.36.0 theorems for Balakrishnan kernel monotonicity, nested-domain L^2 energy cancellation, and critical scaling identities (ALL_ZERO_BAD)
