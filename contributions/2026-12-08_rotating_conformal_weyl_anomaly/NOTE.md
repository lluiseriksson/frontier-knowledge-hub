# Rotating conformal boundaries in gravity: locality and vanishing Weyl anomalies (`arXiv:2612.11659`)

- **Cycle:** `#2005` | **Contrib:** `#18516` | **Sweep:** `#20012`
- **Opportunity ID:** `OPP-2026-12-08-20042`
- **Domain:** `AdS/CFT & Gravitational Partition Functions (hep-th)`
- **Python Verifier (`-W error`):** [`verify_rotating_conformal_weyl_anomaly.py`](./verify_rotating_conformal_weyl_anomaly.py) — `CHECKS=87`, `OVERALL: ALL PASS`, `CERT_SHA256=9493646d05f937717bb7451aa90df4271d56f7e52383267f12d26bbf76b218b8`
- **Lean 4.36.0 Module:** [`lean/RotatingConformalWeylAnomaly.lean`](./lean/RotatingConformalWeylAnomaly.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves Kerr-AdS Casimir-Weyl anomaly shift a*beta*(x1-x2)^2/(12*x1*x2) >= 0 with exact isotropic diagonal vanishing (omega1 = +/- omega2).

- Verified 87 exact-Q rotating boundary partition shifts, causal margins 1 - omega^2 = (1-w)(1+w) > 0, and squashed-sphere metric norms
- Formalized 20 Init-only Lean 4.36.0 theorems including causalFactor_split, weylShiftNum_symm, and weylShiftNum_isotropic_zero (ALL_ZERO_BAD)
