# Boundary singularity and renormalization for linear evolution PDEs with Brownian boundary data (`arXiv:2612.10307`)

- **Cycle:** `#2619` | **Contrib:** `#21854` | **Sweep:** `#24185`
- **Opportunity ID:** `OPP-2026-12-09-24090`
- **Domain:** `Probability, Mathematical Physics & Linear KdV PDEs (math.PR, math-ph, math.AP)`
- **Python Verifier (`-W error`):** [`verify_brownian_kdv_spatial_cov.py`](./verify_brownian_kdv_spatial_cov.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5d0808a5a5e12007364ccd5a953b38ecfcdbe2bdf9c7efd4f6a4813c39efe76a`
- **Lean 4.36.0 Module:** [`lean/BrownianKdvSpatialCov.lean`](./lean/BrownianKdvSpatialCov.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact spatial covariance kernel K(x,y)=(x+y)/(x^2+xy+y^2) PSD identity 4(x^2+xy+y^2)^2-9xy(x+y)^2=(x-y)^2(4x^2+7xy+4y^2), -1 homogeneity, and alpha^3=1.

- Verified 3 exact-Q degree-4 KdV spatial covariance PSD gap factorization, homogeneity/renormalization ratio, and Q[alpha]/(alpha^2+alpha+1) checks
- Formalized 20 Init-only Lean 4.36.0 theorems including k_denom_double_identity, k_denom_ge_3xy, and k_scale_denom (ALL_ZERO_BAD)
