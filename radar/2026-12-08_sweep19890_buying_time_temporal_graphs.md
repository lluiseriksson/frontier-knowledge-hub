# Sweep #19890 — Buying Time in Temporal Graphs (`arXiv:2612.11241`, Cycle #1883)

- **Date:** 2026-12-08
- **Paper:** *Buying Time in Temporal Graphs*, `arXiv:2612.11241` (`Parameterized Complexity & Temporal Graphs (cs.CC)`)
- **Contribution:** [#18394 — `contributions/2026-12-08_buying_time_temporal_graphs/NOTE.md`](../contributions/2026-12-08_buying_time_temporal_graphs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19920` | **Verifier SHA-256:** `16e6e2f58f7c687d65f71fcae04ccda8bfd5558e06be0b81845cb7eb6fddb367`
- **Verification:** **CLEAN PASS** — `python -W error verify_buying_time_temporal_graphs.py` -> `CHECKS=19`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BuyingTimeTemporalGraphs.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q harmonic H_n dyadic differences, optimal Set Cover <-> WTA reduction instances with greedy ratio <= H_4, and lifetime dichotomy thresholds L=1..7
- Formalized 20 Init-only Lean 4.36.0 theorems for overlap regime L in {3,4}, hard non-approx regime L >= 5, and greedy harmonic inapproximability margins (ALL_ZERO_BAD)
