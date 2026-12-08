# Sweep #19331 — Bases Over a Fixed Field and the Axiom of Choice (`arXiv:2612.11596`, Cycle #1769)

- **Date:** 2026-12-08
- **Paper:** *Bases Over a Fixed Field and the Axiom of Choice*, `arXiv:2612.11596` (`Set Theory, Foundations & Linear Algebra (math.LO)`)
- **Contribution:** [#17940 — `contributions/2026-12-08_bases_fixed_field_axiom_of_choice/NOTE.md`](../contributions/2026-12-08_bases_fixed_field_axiom_of_choice/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19361` | **Verifier SHA-256:** `75a6ffebcae91d47700cf4d390b663d304a3e28e90b20c0e53bd94a3bb1420af`
- **Verification:** **CLEAN PASS** — `python -W error verify_bases_fixed_field_axiom_of_choice.py` -> `CHECKS=12`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BasesFixedFieldAxiomOfChoice.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified F_2^4 greedy ordered-basis matrix inversion, functional kernel retraction g(v - f(v)a) = 0 across all subspace vectors, and lexicographic minimal-support partition choice
- Formalized 20 Init-only Lean 4.36.0 theorems for scalar-extension retraction, F_2 XOR involution, Hartogs proper omission, and rank-nullity bounds (ALL_ZERO_BAD)
