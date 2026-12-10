# Sweep #25746 — Components and Diameters of Generalized Generating Graphs (`arXiv:2612.09712`, Cycle #2845)

- **Date:** 2026-12-10
- **Paper:** *Components and Diameters of Generalized Generating Graphs*, `arXiv:2612.09712` (`Group Theory & Combinatorics, Finite p-Group Generating Graphs (math.GR)`)
- **Contribution:** [#23235 — `contributions/2026-12-10_generalized_generating_graphs_p_groups/NOTE.md`](../contributions/2026-12-10_generalized_generating_graphs_p_groups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25651` | **Verifier SHA-256:** `ecb05f8347fa921f8a308bc4ed3e13b99873d74003688972eba9edbf5231caa2`
- **Verification:** **CLEAN PASS** — `python -W error verify_generating_graphs.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GeneralizedGeneratingGraphs.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering class-3 unit-algebra associativity, p | comb(p,k) Frobenius power vanishing, and multipartite blowup edge counts
- Formalized 20 Init-only Lean 4.36.0 theorems including unit_algebra_assoc_c, unit_algebra_commutator_c, and multipartite_edges_even (ALL_ZERO_BAD)
