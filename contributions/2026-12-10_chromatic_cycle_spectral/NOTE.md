# A Brualdi-Hoffman-Turán problem for cycles under chromatic constraints (`arXiv:2612.08777`)

- **Cycle:** `#3205` | **Contrib:** `#25460` | **Sweep:** `#28331`
- **Opportunity ID:** `OPP-2026-12-10-28236`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_chromatic_cycle_spectral.py`](./verify_chromatic_cycle_spectral.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cd4c26bb3efa12e5fd4702559a40ae5d3fcb6a2fea3099f1c74b22c98625ebd5`
- **Lean 4.36.0 Module:** [`ChromaticCycleSpectral.lean`](./ChromaticCycleSpectral.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies tight clique spectral bound (2k-(k-1))^2 = 4m - k^2 + 1 eq:cycle-upper, eigenvector variance flatness decomposition eq:mass-flatness, and chromatic boundary partitions thm:high/thm:low with Delta = 22/5.

- Verified 3 exact-Q spectral-graph suites confirming clique boundary equality, positive eigenvector variance decomposition, and cross-degree irregularity Delta
- Formalized 20 Init-only Lean 4.36.0 theorems including clique_spectral_bound_tight, chromatic_threshold_gap, and bipartite_cross_degree_nonneg (ALL_ZERO_BAD)
