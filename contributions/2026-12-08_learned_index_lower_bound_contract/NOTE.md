# The Case for Synthesizing Dataset-Specific Indexes (`arXiv:2612.11649`)

- **Cycle:** `#2085` | **Contrib:** `#18751` | **Sweep:** `#20537`
- **Opportunity ID:** `OPP-2026-12-08-20567`
- **Domain:** `Synthesized Learned Indexes & Hoare Contracts (cs.DB)`
- **Python Verifier (`-W error`):** [`verify_learned_index_lower_bound_contract.py`](./verify_learned_index_lower_bound_contract.py) — `CHECKS=36`, `OVERALL: ALL PASS`, `CERT_SHA256=aa28816a924d62aeda957752b4642b90580669f6b6493c1902cabe87dcd5bb86`
- **Lean 4.36.0 Module:** [`lean/LearnedIndexLowerBoundContract.lean`](./lean/LearnedIndexLowerBoundContract.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies binary-search lower-bound Hoare postcondition CorrectLB(A, k, p) on sorted arrays, midpoint strict interval shrink, and prefix/suffix bounds.

- Verified 36 exact integer lower-bound queries across empty, singleton, duplicate, and signed sorted arrays
- Formalized 20 Init-only Lean 4.36.0 theorems including midpointNat_strict_left, lb_left_shrink, and lb_boundary_gap (ALL_ZERO_BAD)
