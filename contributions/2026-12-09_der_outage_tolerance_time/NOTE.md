# Outage-Tolerance Time Under DER Communication Loss (`arXiv:2612.10661`)

- **Cycle:** `#2492` | **Contrib:** `#20997` | **Sweep:** `#23168`
- **Opportunity ID:** `OPP-2026-12-09-22694`
- **Domain:** `Power Systems DER Communication Loss & Outage-Tolerance Time (eess.SY)`
- **Python Verifier (`-W error`):** [`verify_der_outage_tolerance_time.py`](./verify_der_outage_tolerance_time.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=57a5d1754ee098b21ab36d4d2d55adb41856c381910ff846ca77d25d15ecd6dd`
- **Lean 4.36.0 Module:** [`lean/DerOutageToleranceTime.lean`](./lean/DerOutageToleranceTime.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies voltage-envelope violation metric nu(y) >= 0, DER power curtailment cap min(c_g P_g, a_gt), and battery efficiency round-trip drop.

- Verified 3 exact-Q voltage violation max-envelope, DER curtailment min-cap, and storage efficiency round-trip dissipation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including viol_zero_inside, der_dispatch_monotone, and eff_loss_factor_nonpos (ALL_ZERO_BAD)
