# DUEL: multiclass feature selection for nearest-neighbour classifiers with one error account per class pair (`arXiv:2612.11147`)

- **Cycle:** `#2266` | **Contrib:** `#19202` | **Sweep:** `#21163`
- **Opportunity ID:** `OPP-2026-12-08-21193`
- **Domain:** `Nearest-Neighbour Feature Selection & Schur Complements (cs.CV, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_duel_mahalanobis_schur_gain.py`](./verify_duel_mahalanobis_schur_gain.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0566c4c723394d28518dc612e1cac3abcd00556953eafe9f1d4a938b6002942d`
- **Lean 4.36.0 Module:** [`lean/DuelMahalanobisSchurGain.lean`](./lean/DuelMahalanobisSchurGain.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sequential 2D Mahalanobis Schur-complement conservation D_{S U {f}} = D_S + m_p(f|S), non-negativity, and stationary conditional-mean optimality.

- Verified 3 exact-Q 2x2 covariance blocks confirming sequential Schur Mahalanobis additivity and orthogonal zero-gain recovery
- Formalized 20 Init-only Lean 4.36.0 theorems including mahalanobis2_eq_schur_split, mahalanobis2_nonneg, and mahalanobis2_ge_marginal (ALL_ZERO_BAD)
