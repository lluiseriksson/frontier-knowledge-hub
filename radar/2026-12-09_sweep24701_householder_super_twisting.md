# Sweep #24701 — Householder-Based Design of Multivariable Super-Twisting Algorithm (`arXiv:2612.10115`, Cycle #2690)

- **Date:** 2026-12-09
- **Paper:** *Householder-Based Design of Multivariable Super-Twisting Algorithm*, `arXiv:2612.10115` (`Systems and Control, Multivariable Sliding Mode Control (eess.SY)`)
- **Contribution:** [#22295 — `contributions/2026-12-09_householder_super_twisting/NOTE.md`](../contributions/2026-12-09_householder_super_twisting/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24606` | **Verifier SHA-256:** `91a69fe04470b79290357065c68684302ec2b892ce665d48454f94129a5d227a`
- **Verification:** **CLEAN PASS** — `python -W error verify_householder_super_twisting.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HouseholderSuperTwisting.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Householder reflection symmetries/involutions (dims 2,3,4), convex-hull polytopic mixing, and STA gain c(sigma) > alpha
- Formalized 20 Init-only Lean 4.36.0 theorems including householder_involution_1d, sta_gain_sq_strict, and polytopic_between_vertices (ALL_ZERO_BAD)
