# Weighted Entropy and Pressure of Induced Amenable Group Actions (`arXiv:2612.10441`)

- **Cycle:** `#2573` | **Contrib:** `#21463` | **Sweep:** `#23694`
- **Opportunity ID:** `OPP-2026-12-09-23599`
- **Domain:** `Dynamical Systems, Amenable Group Actions & Weighted Entropy Towers (math.DS)`
- **Python Verifier (`-W error`):** [`verify_amenable_weighted_entropy.py`](./verify_amenable_weighted_entropy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=221361235f6d0d445e9dc675de663fc3ca64e524f28556c6c751ec836bddff43`
- **Lean 4.36.0 Module:** [`lean/AmenableWeightedEntropy.lean`](./lean/AmenableWeightedEntropy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies factor-tower weighted measure entropy inequalities, empirical m-tuple barycenter simplex mass, and zero-factor collapse.

- Verified 3 exact-Q factor-tower weighted entropy envelope, empirical barycenter unit mass, and zero-entropy collapse checks
- Formalized 20 Init-only Lean 4.36.0 theorems including weighted_entropy_nonneg, weighted_upper_monotone, and weighted_entropy_pos_first (ALL_ZERO_BAD)
