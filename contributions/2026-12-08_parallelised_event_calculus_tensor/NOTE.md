# Parallelised Inference in the Event Calculus (`arXiv:2612.11401`)

- **Cycle:** `#2150` | **Contrib:** `#18816` | **Sweep:** `#20602`
- **Opportunity ID:** `OPP-2026-12-08-20632`
- **Domain:** `Temporal Logic & Probabilistic Event Calculus (cs.AI, cs.DC, cs.LO)`
- **Python Verifier (`-W error`):** [`verify_parallelised_event_calculus_tensor.py`](./verify_parallelised_event_calculus_tensor.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7a4200929da35549fb5ed5395dcc6958c5287e77bc327c83c20f27a97e7fbd03`
- **Lean 4.36.0 Module:** [`lean/ParallelisedEventCalculusTensor.lean`](./lean/ParallelisedEventCalculusTensor.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies probabilistic Event Calculus affine prefix scan recurrence, associative operator composition, and discrete Boolean inertia equivalence.

- Verified 3 exact-Q probabilistic Event-Calculus prefix scans matching step-by-step recurrence evaluation
- Formalized 20 Init-only Lean 4.36.0 theorems including ecComp_two_steps, ecAffine_le_unit, and ecCompA_assoc (ALL_ZERO_BAD)
