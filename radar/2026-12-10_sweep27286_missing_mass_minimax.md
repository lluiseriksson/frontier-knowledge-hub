# Sweep #27286 — Minimax Missing-Mass Estimation Beyond Uniformity (`arXiv:2612.09184`, Cycle #3050)

- **Date:** 2026-12-10
- **Paper:** *Minimax Missing-Mass Estimation Beyond Uniformity*, `arXiv:2612.09184` (`Statistics Theory & Information Theory (math.ST; cs.IT)`)
- **Contribution:** [#24565 — `contributions/2026-12-10_missing_mass_minimax/NOTE.md`](../contributions/2026-12-10_missing_mass_minimax/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27191` | **Verifier SHA-256:** `293765834ed10df6be0f7144512b2b4e7585d66e001779074d4d64c9ea5d3a5a`
- **Verification:** **CLEAN PASS** — `python -W error verify_missing_mass.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MissingMassMinimax.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q statistical suites covering residual Schur variance bounds, orthogonal variance-band minimization at w=1, and critical scale interpolation
- Formalized 20 Init-only Lean 4.36.0 theorems including schur_cov_two_cs, variance_band_min_at_one, and critical_interp_between (ALL_ZERO_BAD)
