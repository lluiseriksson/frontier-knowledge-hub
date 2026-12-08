# Counting and Concentration on Pseudorandom Hypergraphs (`arXiv:2612.11299`)

- **Cycle:** `#1871` | **Contrib:** `#18382` | **Sweep:** `#19878`
- **Opportunity ID:** `OPP-2026-12-08-19908`
- **Domain:** `Extremal Combinatorics & Hypergraph Containers (math.CO)`
- **Python Verifier (`-W error`):** [`verify_pseudorandom_hypergraph_counting.py`](./verify_pseudorandom_hypergraph_counting.py) — `CHECKS=25`, `OVERALL: ALL PASS`, `CERT_SHA256=da82b9abfb7f5fbca3199b6cb2f4b38d925fd3d4ef461ab6f1100c49f44cd78e`
- **Lean 4.36.0 Module:** [`lean/PseudorandomHypergraphCounting.lean`](./lean/PseudorandomHypergraphCounting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes container pattern counts <= 2 prod (mu(F_I)+delta), sharp d-partite graph epsilon <= (eta/d^2) min prod, and d >= 2k^2 hypergraph star obstructions.

- Verified exact Q 3-partite triangle container bounds, cycle-graph degree product epsilon thresholds, star dimension d >= 2k^2 separation, and quadratic Hoeffding exponents
- Formalized 20 Init-only Lean 4.36.0 theorems for star dimension d >= 2k^2 > k+1 separation, container product monotonicity, and Hoeffding doubling laws (ALL_ZERO_BAD)
