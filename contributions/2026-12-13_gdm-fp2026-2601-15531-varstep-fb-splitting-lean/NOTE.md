# formal-papers-2026: Variable-Stepsize Distributed Forward-Backward Splitting (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Atenas-Dao-Tam), [github:google-deepmind/formal-papers-2026/2601.15531](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.15531)
- **Date (UTC):** 2026-12-13T09:43:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`966b5ae7cf65f1e1`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_varstep_fb_splitting.py`](src/verify_gdm_varstep_fb_splitting.py), [`lean/GdmVarstepFbSplitting.lean`](lean/GdmVarstepFbSplitting.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.15531](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.15531)) formalizes Atenas, Dao, and Tam's variable-stepsize distributed forward-backward splitting in Lean 4.

## Our Verified Contribution

1. **Universal Relocated-Fixed-Point Contraction Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Variable-Stepsize Splitting Audit (Python `0/0/0`, `966b5ae7cf65f1e1`):** exact rational/integer audit.
