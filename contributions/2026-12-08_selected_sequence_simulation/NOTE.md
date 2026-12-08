# Selected-Sequence Simulation (`arXiv:2612.11132`)

- **Cycle:** `#1914` | **Contrib:** `#18425` | **Sweep:** `#19921`
- **Opportunity ID:** `OPP-2026-12-08-19951`
- **Domain:** `Information Theory & Channel Simulation (cs.IT)`
- **Python Verifier (`-W error`):** [`verify_selected_sequence_simulation.py`](./verify_selected_sequence_simulation.py) — `CHECKS=41`, `OVERALL: ALL PASS`, `CERT_SHA256=3608e6bed4d7576d17ff4b7773d495ceaa19a4ef8c4be978c3f9d6277a928ef2`
- **Lean 4.36.0 Module:** [`lean/SelectedSequenceSimulation.lean`](./lean/SelectedSequenceSimulation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Determines first-order simulation capacity D(q||p) and second-order dispersion sqrt(nV) Phi^{-1}(1-delta) for selected-sequence sampling via non-asymptotic TV converses and noisy R_W thresholds.

- Verified exact Q non-asymptotic TV converse vs Bernoulli union bound, exact 1-bit K=2 simulation achieving TV=0, and Pinsker chi^2(q||p) >= 2 d_TV^2 checks
- Formalized 20 Init-only Lean 4.36.0 theorems proving the inductive Bernoulli union bound 1 - (1 - u)^k <= k * u and Pinsker chi-square ordering (ALL_ZERO_BAD)
