# Sweep #19980 — Support Vector Machines as Degenerate Fermi and Bose Systems: Exclusion, Residual Entropy and Condensation in Margin Classifiers (`arXiv:2612.11257`, Cycle #1973)

- **Date:** 2026-12-08
- **Paper:** *Support Vector Machines as Degenerate Fermi and Bose Systems: Exclusion, Residual Entropy and Condensation in Margin Classifiers*, `arXiv:2612.11257` (`Machine Learning & Statistical Mechanics Classifiers (cs.LG)`)
- **Contribution:** [#18484 — `contributions/2026-12-08_svm_fermi_bose_exclusion/NOTE.md`](../contributions/2026-12-08_svm_fermi_bose_exclusion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20010` | **Verifier SHA-256:** `63f08e6ff60183df032c41f9ef23dbe59b432f81a78847fce31b10a5f9dc7d65`
- **Verification:** **CLEAN PASS** — `python -W error verify_svm_fermi_bose_exclusion.py` -> `CHECKS=33`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SvmFermiBoseExclusion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 33 exact-Q Fermi occupancy complement rules n_F(E) + n_F(2*mu - E) = 1, finite Bose geometric sums, and PSD SVM Gram energies
- Formalized 20 Init-only Lean 4.36.0 theorems including pauliBoxPoly_four_le_sq, geomSeries_step_two, and charge_neutral_pair_balance (ALL_ZERO_BAD)
