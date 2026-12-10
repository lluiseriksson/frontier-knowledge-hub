# Sweep #28283 — Mizohata-Takeuchi with weights satisfying dimensionality properties (`arXiv:2612.08904`, Cycle #3157)

- **Date:** 2026-12-10
- **Paper:** *Mizohata-Takeuchi with weights satisfying dimensionality properties*, `arXiv:2612.08904` (`Classical Analysis and ODEs (math.CA)`)
- **Contribution:** [#25412 — `contributions/2026-12-10_mizohata_takeuchi_dim/NOTE.md`](../contributions/2026-12-10_mizohata_takeuchi_dim/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28188` | **Verifier SHA-256:** `18bd1592d64cbe45bea0d1c6bff81e94f39f052da93a35e787753c6e2cc13394`
- **Verification:** **CLEAN PASS** — `python -W error verify_mizohata_takeuchi_dim.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MizohataTakeuchiDim.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q harmonic-analysis suites confirming beta_m/p_m cleared identities, k=2 exponent match, and weighted Fourier extension Parseval inequality
- Formalized 20 Init-only Lean 4.36.0 theorems including cleared_mainjj_beta, critical_k2_exponent_denom, and parseval_weighted_l2_bound (ALL_ZERO_BAD)
