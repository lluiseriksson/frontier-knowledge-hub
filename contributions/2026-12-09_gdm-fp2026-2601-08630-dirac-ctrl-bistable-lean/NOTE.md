# formal-papers-2026: Optimal Dirac Controls for Time-Periodic Bistable ODEs (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Nadin-Nahmani-Vauchelet), [github:google-deepmind/formal-papers-2026/2601.08630](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.08630)
- **Date (UTC):** 2026-12-10T01:59:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`399521f60b2df840`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_dirac_ctrl_bistable.py`](src/verify_gdm_dirac_ctrl_bistable.py), [`lean/GdmDiracCtrlBistable.lean`](lean/GdmDiracCtrlBistable.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.08630](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.08630)) formalizes Nadin, Nahmani, and Vauchelet's optimal Dirac impulse controls for time-periodic bistable ODEs in Lean 4.

## Our Verified Contribution

1. **Universal Bistable Pontryagin Impulse Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Dirac Bistable Control Audit (Python `0/0/0`, `399521f60b2df840`):** exact rational/integer audit.
