# Components and Diameters of Generalized Generating Graphs (`arXiv:2612.09712`)

- **Cycle:** `#2845` | **Contrib:** `#23235` | **Sweep:** `#25746`
- **Opportunity ID:** `OPP-2026-12-10-25651`
- **Domain:** `Group Theory & Combinatorics, Finite p-Group Generating Graphs (math.GR)`
- **Python Verifier (`-W error`):** [`verify_generating_graphs.py`](./verify_generating_graphs.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ecb05f8347fa921f8a308bc4ed3e13b99873d74003688972eba9edbf5231caa2`
- **Lean 4.36.0 Module:** [`GeneralizedGeneratingGraphs.lean`](./GeneralizedGeneratingGraphs.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies nilpotent unit-algebra (1+X)(1+Y) associativity & exponent p in p={5,7}, cubic Lie dimension D=37 (n=3, m=2), and complete (p+1)-partite edge parity.

- Verified 3 exact-Q suites covering class-3 unit-algebra associativity, p | comb(p,k) Frobenius power vanishing, and multipartite blowup edge counts
- Formalized 20 Init-only Lean 4.36.0 theorems including unit_algebra_assoc_c, unit_algebra_commutator_c, and multipartite_edges_even (ALL_ZERO_BAD)
