# Sweep #26273 — On Uniform Plunge Profiles for Time-Frequency Localization Operators (`arXiv:2612.09514`, Cycle #2927)

- **Date:** 2026-12-10
- **Paper:** *On Uniform Plunge Profiles for Time-Frequency Localization Operators*, `arXiv:2612.09514` (`Functional Analysis & Spectral Theory (math.FA; math.SP)`)
- **Contribution:** [#23692 — `contributions/2026-12-10_plunge_profiles_localization/NOTE.md`](../contributions/2026-12-10_plunge_profiles_localization/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26178` | **Verifier SHA-256:** `432eed98e42a731e9c2c65d805e2464dc5d94b7073ea8087cbf7bc2402dd044a`
- **Verification:** **CLEAN PASS** — `python -W error verify_plunge_profiles.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PlungeProfilesLocalization.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering (j+1)^(-2) partial sums < 1 - 1/(M+1), 3x3 Householder PSD trace convexity, and disjoint domain additivity
- Formalized 20 Init-only Lean 4.36.0 theorems including ahlfors_cantor_strict_denom, berezin_lieb_2x2_diag_le_trace_sq, and quadratic_convex_subhomog (ALL_ZERO_BAD)
