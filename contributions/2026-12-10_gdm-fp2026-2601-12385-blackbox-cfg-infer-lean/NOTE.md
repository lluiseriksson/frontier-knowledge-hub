# formal-papers-2026: Black-Box Context-Free Grammar Inference for Complex Programming Languages (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Li-Chen et al.), [github:google-deepmind/formal-papers-2026/2601.12385](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12385)
- **Date (UTC):** 2026-12-11T09:38:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bcb3fb7664ce1fb3`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_blackbox_cfg_infer.py`](src/verify_gdm_blackbox_cfg_infer.py), [`lean/GdmBlackboxCfgInfer.lean`](lean/GdmBlackboxCfgInfer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.12385](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12385)) formalizes Li, Chen et al.'s black-box context-free grammar inference algorithms for complex languages in Lean 4.

## Our Verified Contribution

1. **Universal Nonterminal-Decomposition Oracle Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Black-Box CFG Inference Audit (Python `0/0/0`, `bcb3fb7664ce1fb3`):** exact rational/integer audit.
