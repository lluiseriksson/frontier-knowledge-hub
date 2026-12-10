# Charged-particle motion in the five-dimensional charged rotating AdS black hole in closed form (`arXiv:2612.09869`)

- **Cycle:** `#2801` | **Contrib:** `#23191` | **Sweep:** `#25702`
- **Opportunity ID:** `OPP-2026-12-10-25607`
- **Domain:** `General Relativity & 5D Gauged Supergravity, CCLP Rotating AdS Black Holes (gr-qc, hep-th)`
- **Python Verifier (`-W error`):** [`verify_cclp_5d_bh.py`](./verify_cclp_5d_bh.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2df2e278c5c0f8e287e5883160fd7d421f08ef921fe07cbce281e71b4c4e4758`
- **Lean 4.36.0 Module:** [`lean/CCLPFiveDBH.lean`](./lean/CCLPFiveDBH.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies CCLP rational identity W = Delta_theta/(Xi_1*Xi_2) across Pythagorean triples, horizon polynomial r^2*Delta_r, and 5D Chern-Simons Ricci trace (-14/5, coeff 1/12).

- Verified 3 exact-Q suites covering CCLP W-factor identity, horizon polynomial limits, and 5D Einstein-Maxwell-CS scalar trace identity
- Formalized 20 Init-only Lean 4.36.0 theorems including cclp_W_identity, deltaTheta_ads_le_one, and horizonScaled_symm_params (ALL_ZERO_BAD)
