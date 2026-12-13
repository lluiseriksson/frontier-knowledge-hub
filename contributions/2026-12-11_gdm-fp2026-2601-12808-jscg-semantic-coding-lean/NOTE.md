# formal-papers-2026: Joint Source-Channel-Generation Coding (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Wu-Chen et al.), [github:google-deepmind/formal-papers-2026/2601.12808](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12808)
- **Date (UTC):** 2026-12-13T00:34:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2184f325c021781d`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_jscg_semantic_coding.py`](src/verify_gdm_jscg_semantic_coding.py), [`lean/GdmJscgSemanticCoding.lean`](lean/GdmJscgSemanticCoding.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.12808](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12808)) formalizes Wu, Chen et al.'s rate-distortion-perception joint source-channel-generation coding theorems in Lean 4.

## Our Verified Contribution

1. **Universal Rate-Distortion-Perception Capacity Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Semantic JSCG Coding Audit (Python `0/0/0`, `2184f325c021781d`):** exact rational/integer audit.
