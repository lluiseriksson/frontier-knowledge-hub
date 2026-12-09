# On Counterfactual Explanations and Adversarial Examples for Set-Valued Classifiers (`arXiv:2612.11051`)

- **Cycle:** `#2304` | **Contrib:** `#19650` | **Sweep:** `#21646`
- **Opportunity ID:** `OPP-2026-12-09-21676`
- **Domain:** `Set-Valued Classifiers & Counterfactual Explanations (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_set_valued_counterfactual_metric.py`](./verify_set_valued_counterfactual_metric.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=22c0b1d9641837f010e58a0d981063497e20abbf5f5c4690dda0e55a879669e6`
- **Lean 4.36.0 Module:** [`lean/SetValuedCounterfactualMetric.lean`](./lean/SetValuedCounterfactualMetric.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies set-valued symmetric-difference cardinality identity |A ^ B| + |A & B| = |A U B|, adversarial gold-miss offset, and singleton precision gap.

- Verified 3 exact set-valued classifier inclusion, adversarial miss, and singleton counterfactual checks
- Formalized 20 Init-only Lean 4.36.0 theorems including symDiff_plus_inter_eq_union, symDiff_subset_nonneg, and gold_hit_diff (ALL_ZERO_BAD)
