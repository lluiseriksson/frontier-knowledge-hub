# Sweep #25702 — Charged-particle motion in the five-dimensional charged rotating AdS black hole in closed form (`arXiv:2612.09869`, Cycle #2801)

- **Date:** 2026-12-10
- **Paper:** *Charged-particle motion in the five-dimensional charged rotating AdS black hole in closed form*, `arXiv:2612.09869` (`General Relativity & 5D Gauged Supergravity, CCLP Rotating AdS Black Holes (gr-qc, hep-th)`)
- **Contribution:** [#23191 — `contributions/2026-12-10_cclp_5d_ads_rotating_bh/NOTE.md`](../contributions/2026-12-10_cclp_5d_ads_rotating_bh/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25607` | **Verifier SHA-256:** `2df2e278c5c0f8e287e5883160fd7d421f08ef921fe07cbce281e71b4c4e4758`
- **Verification:** **CLEAN PASS** — `python -W error verify_cclp_5d_bh.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CCLPFiveDBH.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering CCLP W-factor identity, horizon polynomial limits, and 5D Einstein-Maxwell-CS scalar trace identity
- Formalized 20 Init-only Lean 4.36.0 theorems including cclp_W_identity, deltaTheta_ads_le_one, and horizonScaled_symm_params (ALL_ZERO_BAD)
