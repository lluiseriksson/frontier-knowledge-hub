# formal-papers-2026: Product-State Approximation Algorithms for the Transverse Field Ising Model (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Lipardi-Mestel et al.), [github:google-deepmind/formal-papers-2026/2601.13106](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.13106)
- **Date (UTC):** 2026-12-13T00:34:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`229adcb3a87ae515`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_tf_ising_product_approx.py`](src/verify_gdm_tf_ising_product_approx.py), [`lean/GdmTfIsingProductApprox.lean`](lean/GdmTfIsingProductApprox.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.13106](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.13106)) formalizes Lipardi, Mestel et al.'s product-state approximation ratios for transverse-field Ising Hamiltonians in Lean 4.

## Our Verified Contribution

1. **Universal Bloch-Sphere SDP Rounding Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Transverse Ising Product Audit (Python `0/0/0`, `229adcb3a87ae515`):** exact rational/integer audit.
