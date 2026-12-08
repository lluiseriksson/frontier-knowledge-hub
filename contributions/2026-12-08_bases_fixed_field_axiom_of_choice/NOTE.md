# Bases Over a Fixed Field and the Axiom of Choice (`arXiv:2612.11596`)

- **Cycle:** `#1769` | **Contrib:** `#17940` | **Sweep:** `#19331`
- **Opportunity ID:** `OPP-2026-12-08-19361`
- **Domain:** `Set Theory, Foundations & Linear Algebra (math.LO)`
- **Python Verifier (`-W error`):** [`verify_bases_fixed_field_axiom_of_choice.py`](./verify_bases_fixed_field_axiom_of_choice.py) — `CHECKS=12`, `OVERALL: ALL PASS`, `CERT_SHA256=75a6ffebcae91d47700cf4d390b663d304a3e28e90b20c0e53bd94a3bb1420af`
- **Lean 4.36.0 Module:** [`lean/BasesFixedFieldAxiomOfChoice.lean`](./lean/BasesFixedFieldAxiomOfChoice.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves in ZF that Hamel basis existence over a single arbitrary fixed field K implies the Axiom of Choice via injective matrix retractions and Hartogs column selection.

- Verified F_2^4 greedy ordered-basis matrix inversion, functional kernel retraction g(v - f(v)a) = 0 across all subspace vectors, and lexicographic minimal-support partition choice
- Formalized 20 Init-only Lean 4.36.0 theorems for scalar-extension retraction, F_2 XOR involution, Hartogs proper omission, and rank-nullity bounds (ALL_ZERO_BAD)
