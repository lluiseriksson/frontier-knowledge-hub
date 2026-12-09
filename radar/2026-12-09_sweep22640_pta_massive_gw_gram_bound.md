# Sweep #22640 — Distance scaling and scalar interference in pulsar timing correlations from a massive stochastic gravitational-wave background (`arXiv:2612.10816`, Cycle #2408)

- **Date:** 2026-12-09
- **Paper:** *Distance scaling and scalar interference in pulsar timing correlations from a massive stochastic gravitational-wave background*, `arXiv:2612.10816` (`Massive Stochastic GW-Background PTA Correlations (gr-qc)`)
- **Contribution:** [#20534 — `contributions/2026-12-09_pta_massive_gw_gram_bound/NOTE.md`](../contributions/2026-12-09_pta_massive_gw_gram_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22230` | **Verifier SHA-256:** `8493dd2d86cc1e075c91c4bf6dda53badc5250dee0df6e8e3a82db28f2cac9c9`
- **Verification:** **CLEAN PASS** — `python -W error verify_pta_massive_gw_gram_bound.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PtaMassiveGwGramBound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q BL Gram Cauchy-Schwarz bound, auto-correlation AM-GM ratio eta_BL, and subluminal dispersion checks
- Formalized 20 Init-only Lean 4.36.0 theorems including gramDet_rank1, am_gm_bilinear_sq, and etaMargin_mono_eta (ALL_ZERO_BAD)
