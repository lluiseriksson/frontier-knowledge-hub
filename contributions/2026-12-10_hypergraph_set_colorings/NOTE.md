# Palette sizes and color multiplicities in set colorings of uniform hypergraphs (`arXiv:2612.08712`)

- **Cycle:** `#3230` | **Contrib:** `#25485` | **Sweep:** `#28356`
- **Opportunity ID:** `OPP-2026-12-10-28261`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_hypergraph_set_colorings.py`](./verify_hypergraph_set_colorings.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=de8c478b0b8260971ebf2014bb3d68366ec169b965476188418854291192eb2e`
- **Lean 4.36.0 Module:** [`HypergraphSetColorings.lean`](./HypergraphSetColorings.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact binomial pair-coloring inequalities v(v-1-w) - (binom(v,2)-w) = (v-1)(v/2-w), palette multiplicity Q = binom(2k,k) = {20, 70} thm:palette/thm:reduction, and 3-uniform limits cor:finite-triples.

- Verified 3 exact-Q hypergraph set-coloring suites confirming binomial color-multiplicity identities, B_3=10/B_4=35 thresholds, and 3-uniform palette bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including binomial_half_bound_cleared, set_coloring_lower_one_cleared, and palette_size_pos (ALL_ZERO_BAD)
