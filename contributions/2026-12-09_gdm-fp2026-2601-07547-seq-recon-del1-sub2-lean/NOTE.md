# formal-papers-2026: Sequence Reconstruction for Single-Deletion Two-Substitution Channel (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Song-Cai-Quek), [github:google-deepmind/formal-papers-2026/2601.07547](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07547)
- **Date (UTC):** 2026-12-09T17:56:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5b8b44f3cf931346`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_seq_recon_del1_sub2.py`](src/verify_gdm_seq_recon_del1_sub2.py), [`lean/GdmSeqReconDel1Sub2.lean`](lean/GdmSeqReconDel1Sub2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.07547](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07547)) formalizes Song, Cai, and Quek's sequence reconstruction bound for single-deletion two-substitution channels in Lean 4.

## Our Verified Contribution

1. **Universal Deletion-Substitution Ball Intersection Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Sequence Reconstruction Audit (Python `0/0/0`, `5b8b44f3cf931346`):** exact rational/integer audit.
