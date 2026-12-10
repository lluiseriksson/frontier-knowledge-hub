# Lattice Structure of the Preference Space Under Consistency Orderings (`arXiv:2612.09278`)

- **Cycle:** `#3020` | **Contrib:** `#24535` | **Sweep:** `#27256`
- **Opportunity ID:** `OPP-2026-12-10-27161`
- **Domain:** `Theoretical Economics & Order Theory (econ.TH)`
- **Python Verifier (`-W error`):** [`verify_preference_lattice.py`](./verify_preference_lattice.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f466d4b23f6b1ec736d3f3dbf464f1d06f24e665130f105bf371b9272c530640`
- **Lean 4.36.0 Module:** [`PreferenceConsistencyLattice.lean`](./PreferenceConsistencyLattice.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies consistency ordering partial-order axioms across all 24 permutations of X={0,1,2,3} prop:consistency-relation-partial-order, join-lattice intersection structure thm:upper-lattice, and reversal triangle inequality lem:A01.

- Verified 3 exact combinatorial suites over 24x24 preference-order pairs confirming reflexivity, antisymmetry, transitivity, join-semilattice closure, and Kendall-tau metric triangle bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including boolLe_antisymm, lub_join_universal, and absorption_join_meet (ALL_ZERO_BAD)
