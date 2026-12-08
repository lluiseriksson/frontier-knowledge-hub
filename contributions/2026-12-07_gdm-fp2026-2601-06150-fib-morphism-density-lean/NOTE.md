# formal-papers-2026: Density of Words under Morphism {a,b} (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Jasem Hamoud & Duaa Abdullah), [github:google-deepmind/formal-papers-2026/2601.06150](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06150)
- **Date (UTC):** 2026-12-08T07:43:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fcab9ac6595f123a`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_fib_morphism_density.py`](src/verify_gdm_fib_morphism_density.py), [`lean/GdmFibMorphismDensity.lean`](lean/GdmFibMorphismDensity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.06150](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06150)) formalizes Jasem Hamoud and Duaa Abdullah's density analysis of Fibonacci-morphism binary words in Lean 4.

## Our Verified Contribution

1. **Universal Morphism Parikh-Vector Conservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Binary Morphism Density Audit (Python `0/0/0`, `fcab9ac6595f123a`):** exact-Q/integer verification.
