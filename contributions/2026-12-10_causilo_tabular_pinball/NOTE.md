# Causilo 1.5 Technical Report (`arXiv:2612.08668`)

- **Cycle:** `#3245` | **Contrib:** `#25500` | **Sweep:** `#28371`
- **Opportunity ID:** `OPP-2026-12-10-28276`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_causilo_tabular_pinball.py`](./verify_causilo_tabular_pinball.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a045c5c0b8d300b12c35fa1288addba3311629f2bc28dbdc4d09d7a8bc371c66`
- **Lean 4.36.0 Module:** [`CausiloTabularPinball.lean`](./CausiloTabularPinball.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 999-quantile pinball loss exact L1 symmetry rho_tau(u) >= 0 and avg = |u|/2 (eq:pretraining-reg), trimmed quantile ensemble bound Qbar(tau) = 59/4 (eq:inference-regression), and column permutation equivariance / robust view compression s(r)^2 < 9 (eq:column-invariance, eq:robust-view).

- Verified 3 exact-Q tabular foundation suites confirming 999-quantile pinball L1 equivalence, trimmed mean outlier robustness, and exact column permutation invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including pinball_neg_branch_nonneg, robust_view_saturation_bound, and trimmed_sum_upper_bound (ALL_ZERO_BAD)
