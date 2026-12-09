# Distance scaling and scalar interference in pulsar timing correlations from a massive stochastic gravitational-wave background (`arXiv:2612.10816`)

- **Cycle:** `#2408` | **Contrib:** `#20534` | **Sweep:** `#22640`
- **Opportunity ID:** `OPP-2026-12-09-22230`
- **Domain:** `Massive Stochastic GW-Background PTA Correlations (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_pta_massive_gw_gram_bound.py`](./verify_pta_massive_gw_gram_bound.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8493dd2d86cc1e075c91c4bf6dda53badc5250dee0df6e8e3a82db28f2cac9c9`
- **Lean 4.36.0 Module:** [`lean/PtaMassiveGwGramBound.lean`](./lean/PtaMassiveGwGramBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies breathing-longitudinal Gram Cauchy-Schwarz |Gamma^{BL}|^2 <= Gamma^{BB}*Gamma^{LL}, AM-GM auto bound, and subluminal dispersion.

- Verified 3 exact-Q BL Gram Cauchy-Schwarz bound, auto-correlation AM-GM ratio eta_BL, and subluminal dispersion checks
- Formalized 20 Init-only Lean 4.36.0 theorems including gramDet_rank1, am_gm_bilinear_sq, and etaMargin_mono_eta (ALL_ZERO_BAD)
