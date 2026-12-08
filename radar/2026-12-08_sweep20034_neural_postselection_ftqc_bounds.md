# Sweep #20034 — Online Neural Postselection of Fault-Tolerant Quantum Resources (`arXiv:2612.11713`, Cycle #2027)

- **Date:** 2026-12-08
- **Paper:** *Online Neural Postselection of Fault-Tolerant Quantum Resources*, `arXiv:2612.11713` (`Fault-Tolerant Quantum Postselection & Bayes Bounds (quant-ph)`)
- **Contribution:** [#18538 — `contributions/2026-12-08_neural_postselection_ftqc_bounds/NOTE.md`](../contributions/2026-12-08_neural_postselection_ftqc_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20064` | **Verifier SHA-256:** `b303df8c50fa9435591389689de2d5f36531abd92ff173d5ca093eb8494db12a`
- **Verification:** **CLEAN PASS** — `python -W error verify_neural_postselection_ftqc_bounds.py` -> `CHECKS=30`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NeuralPostselectionFtqcBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 30 exact-Q posterior log-odds classifications, marginalized hidden-syndrome Jensen inequalities, and postselection acceptance tradeoffs
- Formalized 20 Init-only Lean 4.36.0 theorems including jensen_max2_two_state, postselect_err_reverse_jensen, and odds_gap_pos_when_maj (ALL_ZERO_BAD)
