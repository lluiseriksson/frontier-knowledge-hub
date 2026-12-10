# Graph reconstruction from the colours observed along a random walk (`arXiv:2612.09407`)

- **Cycle:** `#2968` | **Contrib:** `#24113` | **Sweep:** `#26759`
- **Opportunity ID:** `OPP-2026-12-10-26664`
- **Domain:** `Probability Theory & Random-Walk Graph Reconstruction (math.PR; cs.DM; math.CO)`
- **Python Verifier (`-W error`):** [`verify_rw_colour_recon.py`](./verify_rw_colour_recon.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3eb1906c82c69d44053dbe1f4cdf007ca2a6bec1f30c13ba0b3f0c09e5043933`
- **Lean 4.36.0 Module:** [`RandomWalkColourReconstruction.lean`](./RandomWalkColourReconstruction.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies stationary edge-colour pair conservation 2|E| p(a,b) = e_{ab} eq:colour-pair-counts, length-3 colour word probability summation eq:word-sum, and n^(4/3) reconstruction threshold scaling eq:two-singletons / thm:main.

- Verified 3 exact-Q suites covering stationary colour-pair symmetry, 3-step random-walk trajectory normalization, and n^4 < m^3 collision decay
- Formalized 20 Init-only Lean 4.36.0 theorems including threshold_cube_beats_fourth, total_edge_colour_sum_twice, and threshold_witness_27_82 (ALL_ZERO_BAD)
