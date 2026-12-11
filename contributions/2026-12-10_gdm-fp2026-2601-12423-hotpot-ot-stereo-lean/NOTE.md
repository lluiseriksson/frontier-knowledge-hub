# formal-papers-2026: HOT-POT Optimal Transport for Sparse Stereo Matching (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Clerc-Quellmalz et al.), [github:google-deepmind/formal-papers-2026/2601.12423](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12423)
- **Date (UTC):** 2026-12-11T09:38:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b637678af34e46ff`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_hotpot_ot_stereo.py`](src/verify_gdm_hotpot_ot_stereo.py), [`lean/GdmHotpotOtStereo.lean`](lean/GdmHotpotOtStereo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.12423](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12423)) formalizes Clerc, Quellmalz et al.'s unbalanced optimal transport formulation HOT-POT for sparse stereo matching in Lean 4.

## Our Verified Contribution

1. **Universal Unbalanced-Kantorovich Disparity Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q HOT-POT Stereo Matching Audit (Python `0/0/0`, `b637678af34e46ff`):** exact rational/integer audit.
