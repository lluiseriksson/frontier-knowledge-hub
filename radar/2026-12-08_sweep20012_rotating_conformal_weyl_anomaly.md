# Sweep #20012 — Rotating conformal boundaries in gravity: locality and vanishing Weyl anomalies (`arXiv:2612.11659`, Cycle #2005)

- **Date:** 2026-12-08
- **Paper:** *Rotating conformal boundaries in gravity: locality and vanishing Weyl anomalies*, `arXiv:2612.11659` (`AdS/CFT & Gravitational Partition Functions (hep-th)`)
- **Contribution:** [#18516 — `contributions/2026-12-08_rotating_conformal_weyl_anomaly/NOTE.md`](../contributions/2026-12-08_rotating_conformal_weyl_anomaly/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20042` | **Verifier SHA-256:** `9493646d05f937717bb7451aa90df4271d56f7e52383267f12d26bbf76b218b8`
- **Verification:** **CLEAN PASS** — `python -W error verify_rotating_conformal_weyl_anomaly.py` -> `CHECKS=87`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RotatingConformalWeylAnomaly.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 87 exact-Q rotating boundary partition shifts, causal margins 1 - omega^2 = (1-w)(1+w) > 0, and squashed-sphere metric norms
- Formalized 20 Init-only Lean 4.36.0 theorems including causalFactor_split, weylShiftNum_symm, and weylShiftNum_isotropic_zero (ALL_ZERO_BAD)
