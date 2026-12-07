# formal-papers-2026: Weighted Kolmogorov Heavy-Tailed Berry-Esseen Impossibility (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Armen Petrosyan), [github:google-deepmind/formal-papers-2026/2601.04490](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.04490)
- **Date (UTC):** 2026-12-07T21:18:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`35afdb68cc5a96b1`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_weighted_kolm_berry.py`](src/verify_gdm_weighted_kolm_berry.py), [`lean/GdmWeightedKolmBerry.lean`](lean/GdmWeightedKolmBerry.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.04490](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.04490)) formalizes Armen Petrosyan's weighted Kolmogorov metric Berry-Esseen impossibility theorem in Lean 4.

## Our Verified Contribution

1. **Universal Heavy-Tail Discrepancy Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Weighted Kolmogorov Heavy-Tail Audit (Python `0/0/0`, `35afdb68cc5a96b1`):** exact-Q/integer verification.
