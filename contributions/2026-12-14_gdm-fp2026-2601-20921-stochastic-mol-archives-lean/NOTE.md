# formal-papers-2026: Stochastic Indexing Primitives for Molecular Archives (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Alpay-Sarioglu), [github:google-deepmind/formal-papers-2026/2601.20921](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.20921)
- **Date (UTC):** 2026-12-14T10:30:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6d8b363647093b47`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_stochastic_mol_archives.py`](src/verify_gdm_stochastic_mol_archives.py), [`lean/GdmStochasticMolArchives.lean`](lean/GdmStochasticMolArchives.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.20921](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.20921)) formalizes Alpay and Sarioglu's stochastic indexing primitives for non-deterministic molecular archives in Lean 4.

## Our Verified Contribution

1. **Universal Molecular-Index Retrieval Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Stochastic Molecular Archive Audit (Python `0/0/0`, `6d8b363647093b47`):** exact rational/integer audit.
