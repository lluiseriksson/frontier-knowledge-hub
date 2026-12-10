# Sweep #27309 — Bounds on Anomalous Neutral Quartic Gauge Couplings via Light-by-Light Scattering (`arXiv:2612.09099`, Cycle #3073)

- **Date:** 2026-12-10
- **Paper:** *Bounds on Anomalous Neutral Quartic Gauge Couplings via Light-by-Light Scattering*, `arXiv:2612.09099` (`High Energy & Nuclear Physics (hep-ph; hep-ex; nucl-ex; nucl-th)`)
- **Contribution:** [#24588 — `contributions/2026-12-10_quartic_gauge_couplings/NOTE.md`](../contributions/2026-12-10_quartic_gauge_couplings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27214` | **Verifier SHA-256:** `30423d1f9130077da0e13baaf77935c4c09c41de963e4056d66b613aa6c52c9f`
- **Verification:** **CLEAN PASS** — `python -W error verify_quartic_gauge_couplings.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuarticGaugeCouplings.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q particle-physics cross-section suites confirming strictly positive aQGC quadratic form, Mandelstam SOS factorization, and c_W^4 * f_Ti / Lambda^4 inversion
- Formalized 20 Init-only Lean 4.36.0 theorems including aqgc_quadratic_sos_identity, aqgc_quadratic_scaled_nonneg, and mandelstam_factor_identity (ALL_ZERO_BAD)
