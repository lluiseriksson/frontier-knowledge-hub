# Blocked Cross-Validation for Generalized Additive Extreme Value Models of Dependent Data (`arXiv:2612.10966`)

- **Cycle:** `#2341` | **Contrib:** `#20077` | **Sweep:** `#22128`
- **Opportunity ID:** `OPP-2026-12-09-22158`
- **Domain:** `Dependent-Data Extreme Value GAMs & Blocked CV (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_blocked_gev_penalized_lik.py`](./verify_blocked_gev_penalized_lik.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=aa7cb1f04ffd942858eccb2744753dbc5f331427eff9e7c831d6285b80986170`
- **Lean 4.36.0 Module:** [`lean/BlockedGevPenalizedLik.lean`](./lean/BlockedGevPenalizedLik.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies spline roughness penalty monotonicity penLogLik <= unpenLogLik and leave-one-block-out CV identity l_(m) + l_(-m) = l(beta).

- Verified 3 exact-Q blocked GEV cross-validation partitions confirming roughness nonnegativity and fold conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including penLogLik2_le_unpen, blockSum3_split1, and penQuad2_scale_beta (ALL_ZERO_BAD)
