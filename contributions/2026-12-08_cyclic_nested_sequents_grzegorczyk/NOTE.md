# Unraveling Loops, Recognizing Cycles: Cyclic Nested Sequents for (Intuitionistic) Grzegorczyk Logic (`arXiv:2612.11111`)

- **Cycle:** `#1928` | **Contrib:** `#18439` | **Sweep:** `#19935`
- **Opportunity ID:** `OPP-2026-12-08-19965`
- **Domain:** `Proof Theory & Modal Logic (cs.LO)`
- **Python Verifier (`-W error`):** [`verify_cyclic_nested_sequents_grzegorczyk.py`](./verify_cyclic_nested_sequents_grzegorczyk.py) — `CHECKS=52`, `OVERALL: ALL PASS`, `CERT_SHA256=03296b4b501153fa0264cd5f077f702e1ebbd291abaf3d859a8109423c76bda8`
- **Lean 4.36.0 Module:** [`lean/CyclicNestedSequentsGrzegorczyk.lean`](./lean/CyclicNestedSequentsGrzegorczyk.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Provides sound and complete cyclic nested sequent calculi for intuitionistic Grzegorczyk logic via structural persistence and infinite progressing-path cycle detection.

- Verified 52 exact combinatorial persistence traces and deterministic pigeonhole cycle detections across finite-state subformula spaces
- Formalized 20 Init-only Lean 4.36.0 theorems for reflexive/transitive SeqMetrics persistence, positive cycle periods, and subformula bounds (ALL_ZERO_BAD)
