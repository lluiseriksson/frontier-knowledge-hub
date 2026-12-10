# Sweep #28331 — A Brualdi-Hoffman-Turán problem for cycles under chromatic constraints (`arXiv:2612.08777`, Cycle #3205)

- **Date:** 2026-12-10
- **Paper:** *A Brualdi-Hoffman-Turán problem for cycles under chromatic constraints*, `arXiv:2612.08777` (`Combinatorics (math.CO)`)
- **Contribution:** [#25460 — `contributions/2026-12-10_chromatic_cycle_spectral/NOTE.md`](../contributions/2026-12-10_chromatic_cycle_spectral/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28236` | **Verifier SHA-256:** `cd4c26bb3efa12e5fd4702559a40ae5d3fcb6a2fea3099f1c74b22c98625ebd5`
- **Verification:** **CLEAN PASS** — `python -W error verify_chromatic_cycle_spectral.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ChromaticCycleSpectral.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q spectral-graph suites confirming clique boundary equality, positive eigenvector variance decomposition, and cross-degree irregularity Delta
- Formalized 20 Init-only Lean 4.36.0 theorems including clique_spectral_bound_tight, chromatic_threshold_gap, and bipartite_cross_degree_nonneg (ALL_ZERO_BAD)
