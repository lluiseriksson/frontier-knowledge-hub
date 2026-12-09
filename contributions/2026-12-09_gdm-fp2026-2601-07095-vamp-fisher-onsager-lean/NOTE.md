# formal-papers-2026: Score-Based VAMP with Fisher-Information Onsager Correction (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Wadayama-Takahashi), [github:google-deepmind/formal-papers-2026/2601.07095](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07095)
- **Date (UTC):** 2026-12-09T12:31:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9c92f7bfda473db7`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_vamp_fisher_onsager.py`](src/verify_gdm_vamp_fisher_onsager.py), [`lean/GdmVampFisherOnsager.lean`](lean/GdmVampFisherOnsager.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.07095](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07095)) formalizes Tadashi Wadayama and Takumi Takahashi's score-based VAMP with Fisher Onsager correction in Lean 4.

## Our Verified Contribution

1. **Universal State-Evolution Variance Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Score-Based VAMP Audit (Python `0/0/0`, `9c92f7bfda473db7`):** exact-Q/integer verification.
