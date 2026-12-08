# Buying Time in Temporal Graphs (`arXiv:2612.11241`)

- **Cycle:** `#1883` | **Contrib:** `#18394` | **Sweep:** `#19890`
- **Opportunity ID:** `OPP-2026-12-08-19920`
- **Domain:** `Parameterized Complexity & Temporal Graphs (cs.CC)`
- **Python Verifier (`-W error`):** [`verify_buying_time_temporal_graphs.py`](./verify_buying_time_temporal_graphs.py) — `CHECKS=19`, `OVERALL: ALL PASS`, `CERT_SHA256=16e6e2f58f7c687d65f71fcae04ccda8bfd5558e06be0b81845cb7eb6fddb367`
- **Lean 4.36.0 Module:** [`lean/BuyingTimeTemporalGraphs.lean`](./lean/BuyingTimeTemporalGraphs.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves W[2]-completeness of q-WTA for fixed lifetimes L >= 3 even on connected snapshots via Set Cover vs polynomial greedy H_n-approximability for L <= 4.

- Verified exact Q harmonic H_n dyadic differences, optimal Set Cover <-> WTA reduction instances with greedy ratio <= H_4, and lifetime dichotomy thresholds L=1..7
- Formalized 20 Init-only Lean 4.36.0 theorems for overlap regime L in {3,4}, hard non-approx regime L >= 5, and greedy harmonic inapproximability margins (ALL_ZERO_BAD)
