# Finite Characterizability of EL and ELI Ontologies (`arXiv:2612.17234`)

- **Cycle:** `#3540` | **Contrib:** `#27655` | **Sweep:** `#30891`
- **Opportunity ID:** `OPP-2026-12-11-30351`
- **Domain:** `Artificial Intelligence (cs.AI); Logic in Computer Science (cs.LO)`
- **Python Verifier (`-W error`):** [`verify_el_eli_finite_characterizability.py`](./verify_el_eli_finite_characterizability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9b98fd356f20af7e66a42703483906a6c641ba6cdd9fcc090f095ec782d98cf2`
- **Lean 4.36.0 Module:** [`ElEliFiniteCharacterizability.lean`](./ElEliFiniteCharacterizability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact EL/ELI ontology finite characterizability semantics: universal 2-element simulation dual J_A for ABox-free EL, left-atomic EL vs unpointed ELI finite-characterizability dichotomy, and minimal frontier counterexample separation.

- Verified 3 exact-Q description-logic suites confirming 2-element simulation dual completeness, pointed-vs-unpointed ELI separation, and frontier polynomial degree
- Formalized 20 Init-only Lean 4.36.0 theorems including simulation_dual_two_elements, left_atomic_el_finite_characterizable, and pointed_lift_ge_nonpointed (ALL_ZERO_BAD)
