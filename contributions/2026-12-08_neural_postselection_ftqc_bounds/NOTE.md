# Online Neural Postselection of Fault-Tolerant Quantum Resources (`arXiv:2612.11713`)

- **Cycle:** `#2027` | **Contrib:** `#18538` | **Sweep:** `#20034`
- **Opportunity ID:** `OPP-2026-12-08-20064`
- **Domain:** `Fault-Tolerant Quantum Postselection & Bayes Bounds (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_neural_postselection_ftqc_bounds.py`](./verify_neural_postselection_ftqc_bounds.py) — `CHECKS=30`, `OVERALL: ALL PASS`, `CERT_SHA256=b303df8c50fa9435591389689de2d5f36531abd92ff173d5ca093eb8494db12a`
- **Lean 4.36.0 Module:** [`lean/NeuralPostselectionFtqcBounds.lean`](./lean/NeuralPostselectionFtqcBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies posterior log-odds threshold p/(1-p) > 1 <=> p > 1/2 and hidden-syndrome Jensen inequality max_l sum_h P(h|vis) P(l|S) <= sum_h P(h|vis) max_l P(l|S).

- Verified 30 exact-Q posterior log-odds classifications, marginalized hidden-syndrome Jensen inequalities, and postselection acceptance tradeoffs
- Formalized 20 Init-only Lean 4.36.0 theorems including jensen_max2_two_state, postselect_err_reverse_jensen, and odds_gap_pos_when_maj (ALL_ZERO_BAD)
