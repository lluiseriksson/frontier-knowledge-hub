# formal-papers-2026: Term-Based Verification of Diagrammatic Equivalence (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Cailler-Delorme-Perdrix-Tourret), [github:google-deepmind/formal-papers-2026/2602.11035](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.11035)
- **Date (UTC):** 2026-12-17T18:54:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`49aa025983320e97`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_term_diagrammatic_equiv.py`](src/verify_gdm_term_diagrammatic_equiv.py), [`lean/GdmTermDiagrammaticEquiv.lean`](lean/GdmTermDiagrammaticEquiv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.11035](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.11035)) formalizes Cailler, Delorme, Perdrix, and Tourret's term-based verification of diagrammatic equivalence in Lean 4.

## Our Verified Contribution

1. **Universal String-Diagram Rewriting Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Diagrammatic Equivalence Audit (Python `0/0/0`, `49aa025983320e97`):** exact rational/integer audit.
