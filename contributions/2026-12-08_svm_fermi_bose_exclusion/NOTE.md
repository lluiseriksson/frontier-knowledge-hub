# Support Vector Machines as Degenerate Fermi and Bose Systems: Exclusion, Residual Entropy and Condensation in Margin Classifiers (`arXiv:2612.11257`)

- **Cycle:** `#1973` | **Contrib:** `#18484` | **Sweep:** `#19980`
- **Opportunity ID:** `OPP-2026-12-08-20010`
- **Domain:** `Machine Learning & Statistical Mechanics Classifiers (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_svm_fermi_bose_exclusion.py`](./verify_svm_fermi_bose_exclusion.py) — `CHECKS=33`, `OVERALL: ALL PASS`, `CERT_SHA256=63f08e6ff60183df032c41f9ef23dbe59b432f81a78847fce31b10a5f9dc7d65`
- **Lean 4.36.0 Module:** [`lean/SvmFermiBoseExclusion.lean`](./lean/SvmFermiBoseExclusion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Maps box-constrained SVM dual variables 0 <= alpha_i <= C onto Fermi-Dirac exclusion levels with complementary occupancy symmetry and Bose partition condensation.

- Verified 33 exact-Q Fermi occupancy complement rules n_F(E) + n_F(2*mu - E) = 1, finite Bose geometric sums, and PSD SVM Gram energies
- Formalized 20 Init-only Lean 4.36.0 theorems including pauliBoxPoly_four_le_sq, geomSeries_step_two, and charge_neutral_pair_balance (ALL_ZERO_BAD)
