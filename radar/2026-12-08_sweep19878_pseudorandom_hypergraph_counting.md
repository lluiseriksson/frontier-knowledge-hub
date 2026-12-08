# Sweep #19878 — Counting and Concentration on Pseudorandom Hypergraphs (`arXiv:2612.11299`, Cycle #1871)

- **Date:** 2026-12-08
- **Paper:** *Counting and Concentration on Pseudorandom Hypergraphs*, `arXiv:2612.11299` (`Extremal Combinatorics & Hypergraph Containers (math.CO)`)
- **Contribution:** [#18382 — `contributions/2026-12-08_pseudorandom_hypergraph_counting/NOTE.md`](../contributions/2026-12-08_pseudorandom_hypergraph_counting/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19908` | **Verifier SHA-256:** `da82b9abfb7f5fbca3199b6cb2f4b38d925fd3d4ef461ab6f1100c49f44cd78e`
- **Verification:** **CLEAN PASS** — `python -W error verify_pseudorandom_hypergraph_counting.py` -> `CHECKS=25`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PseudorandomHypergraphCounting.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q 3-partite triangle container bounds, cycle-graph degree product epsilon thresholds, star dimension d >= 2k^2 separation, and quadratic Hoeffding exponents
- Formalized 20 Init-only Lean 4.36.0 theorems for star dimension d >= 2k^2 > k+1 separation, container product monotonicity, and Hoeffding doubling laws (ALL_ZERO_BAD)
