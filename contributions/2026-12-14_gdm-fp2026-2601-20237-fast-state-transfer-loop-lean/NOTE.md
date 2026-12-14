# formal-papers-2026: Fast Quantum State Transfer via Loop Weights (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Lippner-Shi), [github:google-deepmind/formal-papers-2026/2601.20237](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.20237)
- **Date (UTC):** 2026-12-14T07:17:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f273cf09a40e91b5`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_fast_state_transfer_loop.py`](src/verify_gdm_fast_state_transfer_loop.py), [`lean/GdmFastStateTransferLoop.lean`](lean/GdmFastStateTransferLoop.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.20237](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.20237)) formalizes Lippner and Shi's fast quantum state transfer via loop weights in Lean 4.

## Our Verified Contribution

1. **Universal Weighted-Adjacency Transfer Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Fast State-Transfer Loop-Weight Audit (Python `0/0/0`, `f273cf09a40e91b5`):** exact rational/integer audit.
