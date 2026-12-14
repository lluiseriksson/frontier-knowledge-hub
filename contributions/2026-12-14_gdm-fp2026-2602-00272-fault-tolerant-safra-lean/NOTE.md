# formal-papers-2026: Fault-Tolerant Safra Termination Detection (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Fokkink-Karlos-Tatman), [github:google-deepmind/formal-papers-2026/2602.00272](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.00272)
- **Date (UTC):** 2026-12-14T20:18:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3085791f5381c3d7`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_fault_tolerant_safra.py`](src/verify_gdm_fault_tolerant_safra.py), [`lean/GdmFaultTolerantSafra.lean`](lean/GdmFaultTolerantSafra.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.00272](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.00272)) formalizes Fokkink, Karlos, and Tatman's fault-tolerant version of Safra's termination detection algorithm in Lean 4.

## Our Verified Contribution

1. **Universal Distributed-Token Termination Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Fault-Tolerant Safra Termination Audit (Python `0/0/0`, `3085791f5381c3d7`):** exact rational/integer audit.
