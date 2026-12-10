# Mizohata-Takeuchi with weights satisfying dimensionality properties (`arXiv:2612.08904`)

- **Cycle:** `#3157` | **Contrib:** `#25412` | **Sweep:** `#28283`
- **Opportunity ID:** `OPP-2026-12-10-28188`
- **Domain:** `Classical Analysis and ODEs (math.CA)`
- **Python Verifier (`-W error`):** [`verify_mizohata_takeuchi_dim.py`](./verify_mizohata_takeuchi_dim.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=18bd1592d64cbe45bea0d1c6bff81e94f39f052da93a35e787753c6e2cc13394`
- **Lean 4.36.0 Module:** [`MizohataTakeuchiDim.lean`](./MizohataTakeuchiDim.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies dimensionality exponents beta_m, p_m, and critical k=2 R-loss matching (n-1)/(n+1) mainjj/best loss/C2 category, Frostman ball-to-cone bounds dim cond cone, and discrete weighted Parseval MT bound MT conj est.

- Verified 3 exact-Q harmonic-analysis suites confirming beta_m/p_m cleared identities, k=2 exponent match, and weighted Fourier extension Parseval inequality
- Formalized 20 Init-only Lean 4.36.0 theorems including cleared_mainjj_beta, critical_k2_exponent_denom, and parseval_weighted_l2_bound (ALL_ZERO_BAD)
