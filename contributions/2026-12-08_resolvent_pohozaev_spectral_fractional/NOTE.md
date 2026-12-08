# A Resolvent-Based Pohozaev Identity for the Spectral Fractional Laplacian (`arXiv:2612.11658`)

- **Cycle:** `#1753` | **Contrib:** `#17924` | **Sweep:** `#19315`
- **Opportunity ID:** `OPP-2026-12-08-19345`
- **Domain:** `Partial Differential Equations & Spectral Analysis (math.AP)`
- **Python Verifier (`-W error`):** [`verify_resolvent_pohozaev_spectral_fractional.py`](./verify_resolvent_pohozaev_spectral_fractional.py) — `CHECKS=23`, `OVERALL: ALL PASS`, `CERT_SHA256=c3bc503067726d28eaaffbeec054dd4dcb7f73498997b03987c42f1c76649eec`
- **Lean 4.36.0 Module:** [`lean/ResolventPohozaevSpectralFractional.lean`](./lean/ResolventPohozaevSpectralFractional.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Expresses the spectral fractional Laplacian Pohozaev boundary term intrinsically via local Dirichlet resolvent normal derivatives |d_nu R(t) u|^2 and Balakrishnan cancellation.

- Verified exact Balakrishnan identity ||v||^2 - t<v, R_D(t) v> = sum lam_j/(lam_j+t) v_j^2, domain monotonicity, and trace Sobolev window s+1/2 < r < 3/2
- Checked exact Pohozaev critical exponent cancellation N / 2*_s - (N - 2s)/2 = 0 at 2*_s = 2N/(N - 2s) across dimensions N = 2..5
- Formalized 20 Init-only Lean 4.36.0 theorems for Balakrishnan kernel monotonicity, nested-domain L^2 energy cancellation, and critical scaling identities (ALL_ZERO_BAD)
