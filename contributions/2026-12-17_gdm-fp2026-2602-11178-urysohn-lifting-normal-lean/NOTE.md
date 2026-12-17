# formal-papers-2026: Normal Spaces via Urysohn's Lemma as a Lifting Property (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Maxton), [github:google-deepmind/formal-papers-2026/2602.11178](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.11178)
- **Date (UTC):** 2026-12-17T21:55:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e6116a9f72698e02`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_urysohn_lifting_normal.py`](src/verify_gdm_urysohn_lifting_normal.py), [`lean/GdmUrysohnLiftingNormal.lean`](lean/GdmUrysohnLiftingNormal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.11178](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.11178)) formalizes Maxton's characterization of normal spaces via Urysohn's lemma as a lifting property in Lean 4.

## Our Verified Contribution

1. **Universal Urysohn-Lifting Separation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Urysohn Lifting Normal Spaces Audit (Python `0/0/0`, `e6116a9f72698e02`):** exact rational/integer audit.
