# Sweep #23147 — Exploring Exotic UV Completions via TTbar Perturbations (`arXiv:2612.10700`, Cycle #2471)

- **Date:** 2026-12-09
- **Paper:** *Exploring Exotic UV Completions via TTbar Perturbations*, `arXiv:2612.10700` (`TTbar Deformations, Hyperbolic Mass-Shell & Hagedorn Regimes (hep-th, math-ph)`)
- **Contribution:** [#20976 — `contributions/2026-12-09_ttbar_hagedorn_dispersion/NOTE.md`](../contributions/2026-12-09_ttbar_hagedorn_dispersion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22673` | **Verifier SHA-256:** `809cbaee74a272bb705e232e55175abfddb3c8b3e302a6d05a9d0d96a50aafb6`
- **Verification:** **CLEAN PASS** — `python -W error verify_ttbar_hagedorn_dispersion.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TtbarHagedornDispersion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q rational rapidity mass-shell e^2 - p^2 = M^2, UV Casimir R*E(R) scaling, and hyperbolic boost checks
- Formalized 20 Init-only Lean 4.36.0 theorems including boost_param_identity, mass_shell_nonneg_from_abs, and mass_shell_scale (ALL_ZERO_BAD)
