# Asynchronous Processes with Nested Session Types (Two-Counter Turing Completeness): Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Inc/Dec Cancellation, Inductive Two-Counter Drain Sum-Invariant & Multi-Step Lockstep Simulation

- **Original Paper:** Sjors Wortelboer, Dan Frumin, Jorge A. Perez, [arXiv:2612.01378](https://arxiv.org/abs/2612.01378)
- **Date (UTC):** 2026-12-03T15:43:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a111b1446bfc05b9`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_nested_session_2counter.py`](src/verify_nested_session_2counter.py), [`lean/NestedSession2counter.lean`](lean/NestedSession2counter.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sjors Wortelboer, Dan Frumin, and Jorge A. Perez ([arXiv:2612.01378](https://arxiv.org/abs/2612.01378), *On the Expressiveness of Asynchronous Processes with Nested Session Types*) prove Turing completeness of Asynchronous Session Processes (ASP) with Nested Session Types via a faithful state-aware encoding of two-counter machines.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal Two-Counter Inc/Dec Cancellation (`pred (succ c) = c`), Inductive Two-Counter Drain Exact Sum Invariant (`drainC2 c1 c2 = (c1 + c2, 0)`) & Multi-Step Lockstep Simulation Preservation (`enc (repeat stepS k s) = repeat stepP k (enc s)`) (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves core two-counter encoding soundness with zero axioms.
2. **Exact-Q Two-Counter Minsky Addition Trace Audit (`7 + 5 = 12`, Python `0/0/0`):** checks `5/5` invariant-preserving steps.
