# formal-papers-2026: Hamming-Johnson-Kneser Spectral Chromatic Bounds (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Steinke-Varona), [github:google-deepmind/formal-papers-2026/2601.01962](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.01962)
- **Date (UTC):** 2026-12-07T02:13:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`79e76d0c30f60957`), Lean 4.36.0 `0 Classical.choice`, `0 sorry`
- **Files:** [`src/verify_gdm_kneser_chromatic_spec.py`](src/verify_gdm_kneser_chromatic_spec.py), [`lean/GdmKneserChromaticSpec.lean`](lean/GdmKneserChromaticSpec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.01962](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.01962)) formalizes Steinke and Varona's spectral chromatic bounds on Hamming, Johnson, and Kneser graph powers in Lean 4.

## Our Verified Contribution

1. **Universal Hoffman-Inertia Chromatic Split (Lean 4 `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Kneser Spectral Chromatic Audit (Python `0/0/0`, `79e76d0c30f60957`):** exact-Q/integer verification.
