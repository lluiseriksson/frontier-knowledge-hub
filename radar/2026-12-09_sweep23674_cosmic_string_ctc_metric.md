# Sweep #23674 — CTCs from cosmic string formation (`arXiv:2612.10509`, Cycle #2553)

- **Date:** 2026-12-09
- **Paper:** *CTCs from cosmic string formation*, `arXiv:2612.10509` (`General Relativity, Cosmic Strings & Closed Timelike Curves (gr-qc)`)
- **Contribution:** [#21443 — `contributions/2026-12-09_cosmic_string_ctc_metric/NOTE.md`](../contributions/2026-12-09_cosmic_string_ctc_metric/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23579` | **Verifier SHA-256:** `5f1e593e2aeeaca4283c7e16175c5be1ca199bff871a8e2ec5a273acfff1d8da`
- **Verification:** **CLEAN PASS** — `python -W error verify_cosmic_string_ctc_metric.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CosmicStringCtcMetric.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q cosmic string azimuthal metric signature flip, timelike Omega-discriminant, and exterior static limit checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ctc_threshold_neg, causal_region_pos, and timelike_disc_nonneg_when_pos_A (ALL_ZERO_BAD)
