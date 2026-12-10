# Bounds on Anomalous Neutral Quartic Gauge Couplings via Light-by-Light Scattering (`arXiv:2612.09099`)

- **Cycle:** `#3073` | **Contrib:** `#24588` | **Sweep:** `#27309`
- **Opportunity ID:** `OPP-2026-12-10-27214`
- **Domain:** `High Energy & Nuclear Physics (hep-ph; hep-ex; nucl-ex; nucl-th)`
- **Python Verifier (`-W error`):** [`verify_quartic_gauge_couplings.py`](./verify_quartic_gauge_couplings.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=30423d1f9130077da0e13baaf77935c4c09c41de963e4056d66b613aa6c52c9f`
- **Lean 4.36.0 Module:** [`QuarticGaugeCouplings.lean`](./QuarticGaugeCouplings.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact SOS positive-definiteness 3*(48 z1^2 + 40 z1 z2 + 11 z2^2) = (12 z1 + 5 z2)^2 + 8 z2^2 eq:diff_xsec_aQGC, Mandelstam positivity, and EFT Weinberg scaling eq:zeta_ft_relation.

- Verified 3 exact-Q particle-physics cross-section suites confirming strictly positive aQGC quadratic form, Mandelstam SOS factorization, and c_W^4 * f_Ti / Lambda^4 inversion
- Formalized 20 Init-only Lean 4.36.0 theorems including aqgc_quadratic_sos_identity, aqgc_quadratic_scaled_nonneg, and mandelstam_factor_identity (ALL_ZERO_BAD)
