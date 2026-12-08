# Sweep #19921 — Selected-Sequence Simulation (`arXiv:2612.11132`, Cycle #1914)

- **Date:** 2026-12-08
- **Paper:** *Selected-Sequence Simulation*, `arXiv:2612.11132` (`Information Theory & Channel Simulation (cs.IT)`)
- **Contribution:** [#18425 — `contributions/2026-12-08_selected_sequence_simulation/NOTE.md`](../contributions/2026-12-08_selected_sequence_simulation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19951` | **Verifier SHA-256:** `3608e6bed4d7576d17ff4b7773d495ceaa19a4ef8c4be978c3f9d6277a928ef2`
- **Verification:** **CLEAN PASS** — `python -W error verify_selected_sequence_simulation.py` -> `CHECKS=41`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SelectedSequenceSimulation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q non-asymptotic TV converse vs Bernoulli union bound, exact 1-bit K=2 simulation achieving TV=0, and Pinsker chi^2(q||p) >= 2 d_TV^2 checks
- Formalized 20 Init-only Lean 4.36.0 theorems proving the inductive Bernoulli union bound 1 - (1 - u)^k <= k * u and Pinsker chi-square ordering (ALL_ZERO_BAD)
