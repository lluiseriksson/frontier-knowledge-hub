# formal-papers-2026: Q-Learning for 3D Coverage in VCSEL Optical Wireless (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Safi-Ahmad-Tavakkolnia), [github:google-deepmind/formal-papers-2026/2602.03526](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.03526)
- **Date (UTC):** 2026-12-15T10:28:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ed354286768f8fdb`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_qlearning_3d_vcsel.py`](src/verify_gdm_qlearning_3d_vcsel.py), [`lean/GdmQlearning3dVcsel.lean`](lean/GdmQlearning3dVcsel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.03526](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.03526)) formalizes Safi, Ahmad, and Tavakkolnia's Q-learning for 3D coverage in VCSEL-based optical wireless systems in Lean 4.

## Our Verified Contribution

1. **Universal Optical-Link Beamforming Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q VCSEL 3D Coverage Q-Learning Audit (Python `0/0/0`, `ed354286768f8fdb`):** exact rational/integer audit.
