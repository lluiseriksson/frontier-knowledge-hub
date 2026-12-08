# Sweep #20602 — Parallelised Inference in the Event Calculus (`arXiv:2612.11401`, Cycle #2150)

- **Date:** 2026-12-08
- **Paper:** *Parallelised Inference in the Event Calculus*, `arXiv:2612.11401` (`Temporal Logic & Probabilistic Event Calculus (cs.AI, cs.DC, cs.LO)`)
- **Contribution:** [#18816 — `contributions/2026-12-08_parallelised_event_calculus_tensor/NOTE.md`](../contributions/2026-12-08_parallelised_event_calculus_tensor/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20632` | **Verifier SHA-256:** `7a4200929da35549fb5ed5395dcc6958c5287e77bc327c83c20f27a97e7fbd03`
- **Verification:** **CLEAN PASS** — `python -W error verify_parallelised_event_calculus_tensor.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ParallelisedEventCalculusTensor.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q probabilistic Event-Calculus prefix scans matching step-by-step recurrence evaluation
- Formalized 20 Init-only Lean 4.36.0 theorems including ecComp_two_steps, ecAffine_le_unit, and ecCompA_assoc (ALL_ZERO_BAD)
