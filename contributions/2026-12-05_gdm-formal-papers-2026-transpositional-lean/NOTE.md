# google-deepmind/formal-papers-2026: Transpositional Rule for Constrained Systems (Constructive Lean 4.36.0 DOF Split)

- **Original Source:** Google DeepMind (formalizing Federico Talamucci), [github:google-deepmind/formal-papers-2026/2601.00032](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00032)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`475588c442880fde`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_fp2026_transp.py`](src/verify_gdm_fp2026_transp.py), [`lean/GdmFp2026Transp.lean`](lean/GdmFp2026Transp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00032)) formalizes Federico Talamucci's *Transpositional rule for constrained systems* (`arXiv:2601.00032`) in Lean 4.36.0.

## Our Verified Contribution

1. **Universal Nonholonomic Constraint DOF Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Constrained System Mode Split Audit (Python `0/0/0`, `475588c442880fde`):** exact-Q/integer verification.
