# Sweep #21646 — On Counterfactual Explanations and Adversarial Examples for Set-Valued Classifiers (`arXiv:2612.11051`, Cycle #2304)

- **Date:** 2026-12-09
- **Paper:** *On Counterfactual Explanations and Adversarial Examples for Set-Valued Classifiers*, `arXiv:2612.11051` (`Set-Valued Classifiers & Counterfactual Explanations (cs.AI)`)
- **Contribution:** [#19650 — `contributions/2026-12-09_set_valued_counterfactual_metric/NOTE.md`](../contributions/2026-12-09_set_valued_counterfactual_metric/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21676` | **Verifier SHA-256:** `22c0b1d9641837f010e58a0d981063497e20abbf5f5c4690dda0e55a879669e6`
- **Verification:** **CLEAN PASS** — `python -W error verify_set_valued_counterfactual_metric.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SetValuedCounterfactualMetric.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact set-valued classifier inclusion, adversarial miss, and singleton counterfactual checks
- Formalized 20 Init-only Lean 4.36.0 theorems including symDiff_plus_inter_eq_union, symDiff_subset_nonneg, and gold_hit_diff (ALL_ZERO_BAD)
