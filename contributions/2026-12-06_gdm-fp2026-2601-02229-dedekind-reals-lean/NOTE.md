# formal-papers-2026: Extended Real Number Arithmetics via Dedekind Cuts (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Andreas H. Hamel), [github:google-deepmind/formal-papers-2026/2601.02229](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.02229)
- **Date (UTC):** 2026-12-07T02:13:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`41a0c53ad3dc0749`), Lean 4.36.0 `0 Classical.choice`, `0 sorry`
- **Files:** [`src/verify_gdm_dedekind_extended_reals.py`](src/verify_gdm_dedekind_extended_reals.py), [`lean/GdmDedekindExtendedReals.lean`](lean/GdmDedekindExtendedReals.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.02229](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.02229)) formalizes Andreas H. Hamel's extended real number arithmetics via Dedekind cuts in Lean 4.

## Our Verified Contribution

1. **Universal Infimum-Supremum Cut Partition (Lean 4 `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Dedekind-Cut Extended Reals Audit (Python `0/0/0`, `41a0c53ad3dc0749`):** exact-Q/integer verification.
