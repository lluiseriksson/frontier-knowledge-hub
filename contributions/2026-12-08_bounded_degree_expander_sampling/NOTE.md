# Extracting Bounded-Degree Expanders from Dense Irregular Hosts with Near-Uniform Sampling (`arXiv:2612.10999`)

- **Cycle:** `#1934` | **Contrib:** `#18445` | **Sweep:** `#19941`
- **Opportunity ID:** `OPP-2026-12-08-19971`
- **Domain:** `Distributed Graph Algorithms & Expander Sampling (cs.DC)`
- **Python Verifier (`-W error`):** [`verify_bounded_degree_expander_sampling.py`](./verify_bounded_degree_expander_sampling.py) — `CHECKS=70`, `OVERALL: ALL PASS`, `CERT_SHA256=4faf51aed1d2c809b51ca7d2db9bf97d287494e79b9be9a67553723c852cca19`
- **Lean 4.36.0 Module:** [`lean/BoundedDegreeExpanderSampling.lean`](./lean/BoundedDegreeExpanderSampling.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Uses Maclaurin symmetric-mean inequalities and dependent-indicator Chernoff/McDiarmid bounds to sample bounded-degree expanders from irregular dense graphs.

- Verified 70 exact-Q Maclaurin symmetric-mean chains E_k^(k-1) <= E_{k-1}^k and exact Cheeger conductance cuts across all subsets of K_{3,3}
- Formalized 20 Init-only Lean 4.36.0 theorems for maclaurin_two_terms, maclaurin_two_le_sum_sq, and mcdiarmidDenom_pos (ALL_ZERO_BAD)
