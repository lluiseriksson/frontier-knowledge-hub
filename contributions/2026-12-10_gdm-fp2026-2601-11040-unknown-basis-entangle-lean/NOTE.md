# formal-papers-2026: Certifying unknown-basis pure-state entanglement dimensionality (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Changhao Yi), [github:google-deepmind/formal-papers-2026/2601.11040](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11040)
- **Date (UTC):** 2026-12-10T14:16:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fbf3dbe817a145df`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_unknown_basis_entangle.py`](src/verify_gdm_unknown_basis_entangle.py), [`lean/GdmUnknownBasisEntangle.lean`](lean/GdmUnknownBasisEntangle.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.11040](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11040)) formalizes Changhao Yi's few-setting entanglement dimensionality certification over unknown bases in Lean 4.

## Our Verified Contribution

1. **Universal Schmidt-Rank Witness Budget Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Unknown-Basis Entanglement Audit (Python `0/0/0`, `fbf3dbe817a145df`):** exact rational/integer audit.
