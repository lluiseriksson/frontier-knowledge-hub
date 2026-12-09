# CTCs from cosmic string formation (`arXiv:2612.10509`)

- **Cycle:** `#2553` | **Contrib:** `#21443` | **Sweep:** `#23674`
- **Opportunity ID:** `OPP-2026-12-09-23579`
- **Domain:** `General Relativity, Cosmic Strings & Closed Timelike Curves (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_cosmic_string_ctc_metric.py`](./verify_cosmic_string_ctc_metric.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5f1e593e2aeeaca4283c7e16175c5be1ca199bff871a8e2ec5a273acfff1d8da`
- **Lean 4.36.0 Module:** [`lean/CosmicStringCtcMetric.lean`](./lean/CosmicStringCtcMetric.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies cosmic string azimuthal metric CTC onset g_{phi phi} < 0 iff a^2 r^2 exp(-alpha t) > 1, timelike quadratic discriminant positivity, and static limit.

- Verified 3 exact-Q cosmic string azimuthal metric signature flip, timelike Omega-discriminant, and exterior static limit checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ctc_threshold_neg, causal_region_pos, and timelike_disc_nonneg_when_pos_A (ALL_ZERO_BAD)
