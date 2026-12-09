# WeaveFuse: Coordinate-Level Knowledge Fusion with Dual-Signal Knowledge-Integrity Screening for One-Shot Federated Learning (`arXiv:2612.10896`)

- **Cycle:** `#2367` | **Contrib:** `#20103` | **Sweep:** `#22154`
- **Opportunity ID:** `OPP-2026-12-09-22184`
- **Domain:** `Federated Coordinate-Level Fusion & CUSUM Integrity Screening (cs.CR, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_weavefuse_cusum_integrity.py`](./verify_weavefuse_cusum_integrity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=928be193d32cdd6886735371daf8ab954fae037306ccceac11535c3ec8f3574f`
- **Lean 4.36.0 Module:** [`lean/WeaveFuseCusumIntegrity.lean`](./lean/WeaveFuseCusumIntegrity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies WeaveFuse coordinate softmax fusion convex enclosure, non-negative CUSUM anomaly state S_t >= 0, and threshold floor tau >= tau_min.

- Verified 3 exact-Q convex coordinate fusion, CUSUM drift recursion, and adaptive tau threshold floor checks
- Formalized 20 Init-only Lean 4.36.0 theorems including coordMix2_ge_min, cusumState_calm, and tauFloor_ge_signal (ALL_ZERO_BAD)
