# Sweep #21163 — DUEL: multiclass feature selection for nearest-neighbour classifiers with one error account per class pair (`arXiv:2612.11147`, Cycle #2266)

- **Date:** 2026-12-08
- **Paper:** *DUEL: multiclass feature selection for nearest-neighbour classifiers with one error account per class pair*, `arXiv:2612.11147` (`Nearest-Neighbour Feature Selection & Schur Complements (cs.CV, cs.LG)`)
- **Contribution:** [#19202 — `contributions/2026-12-08_duel_mahalanobis_schur_gain/NOTE.md`](../contributions/2026-12-08_duel_mahalanobis_schur_gain/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21193` | **Verifier SHA-256:** `0566c4c723394d28518dc612e1cac3abcd00556953eafe9f1d4a938b6002942d`
- **Verification:** **CLEAN PASS** — `python -W error verify_duel_mahalanobis_schur_gain.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DuelMahalanobisSchurGain.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 2x2 covariance blocks confirming sequential Schur Mahalanobis additivity and orthogonal zero-gain recovery
- Formalized 20 Init-only Lean 4.36.0 theorems including mahalanobis2_eq_schur_split, mahalanobis2_nonneg, and mahalanobis2_ge_marginal (ALL_ZERO_BAD)
