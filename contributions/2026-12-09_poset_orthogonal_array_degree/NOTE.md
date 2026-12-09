# Poset Orthogonal Arrays as Algebraic Designs in Multigraphs (`arXiv:2612.10192`)

- **Cycle:** `#2660` | **Contrib:** `#21895` | **Sweep:** `#24226`
- **Opportunity ID:** `OPP-2026-12-09-24131`
- **Domain:** `Combinatorics & Information Theory, Poset Orthogonal Arrays (math.CO, cs.IT)`
- **Python Verifier (`-W error`):** [`verify_poset_orthogonal_array_degree.py`](./verify_poset_orthogonal_array_degree.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f8f1d01f4c3b71179962bef7be72a38fa159da31cac91ce9e6bd94f198615c1a`
- **Lean 4.36.0 Module:** [`lean/PosetOrthogonalArrayDegree.lean`](./lean/PosetOrthogonalArrayDegree.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies poset ideal submodularity wt_P(S U T) + wt_P(S & T) <= wt_P(S) + wt_P(T), OA(4,3,2,2) uniform projection, and N-poset downsets.

- Verified 3 exact-integer N-poset ideal submodularity, binary POA(4, 3, 2, 2) uniform downset fibers, and distributive lattice (8 downsets) checks
- Formalized 20 Init-only Lean 4.36.0 theorems including poa_size_ge_qpow, ideal_modular_equality, and submodular_slack_nonneg (ALL_ZERO_BAD)
