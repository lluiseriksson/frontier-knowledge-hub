# formal-papers-2026: Multi-Criteria Radiotherapy Inverse Robustness via SDP (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Schroeder-Censor-Suss), [github:google-deepmind/formal-papers-2026/2601.17750](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.17750)
- **Date (UTC):** 2026-12-13T21:47:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`50ea30fdb0d0cb47`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_radiotherapy_sdp_robust.py`](src/verify_gdm_radiotherapy_sdp_robust.py), [`lean/GdmRadiotherapySdpRobust.lean`](lean/GdmRadiotherapySdpRobust.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.17750](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.17750)) formalizes Schroeder, Censor, and Suss's multi-criteria inverse robustness in radiotherapy via SDP in Lean 4.

## Our Verified Contribution

1. **Universal Pareto-SDP Dose-Robustness Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Radiotherapy SDP Robustness Audit (Python `0/0/0`, `50ea30fdb0d0cb47`):** exact rational/integer audit.
