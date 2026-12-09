# Sweep #23168 — Outage-Tolerance Time Under DER Communication Loss (`arXiv:2612.10661`, Cycle #2492)

- **Date:** 2026-12-09
- **Paper:** *Outage-Tolerance Time Under DER Communication Loss*, `arXiv:2612.10661` (`Power Systems DER Communication Loss & Outage-Tolerance Time (eess.SY)`)
- **Contribution:** [#20997 — `contributions/2026-12-09_der_outage_tolerance_time/NOTE.md`](../contributions/2026-12-09_der_outage_tolerance_time/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22694` | **Verifier SHA-256:** `57a5d1754ee098b21ab36d4d2d55adb41856c381910ff846ca77d25d15ecd6dd`
- **Verification:** **CLEAN PASS** — `python -W error verify_der_outage_tolerance_time.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DerOutageToleranceTime.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q voltage violation max-envelope, DER curtailment min-cap, and storage efficiency round-trip dissipation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including viol_zero_inside, der_dispatch_monotone, and eff_loss_factor_nonpos (ALL_ZERO_BAD)
