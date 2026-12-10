# formal-papers-2026: Efficient LLR-Domain Decoding of ABS+ Polar Codes (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Chernikov-Trifonov), [github:google-deepmind/formal-papers-2026/2601.10808](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10808)
- **Date (UTC):** 2026-12-10T11:59:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4196b3f5b6d2b083`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_abs_plus_polar_llr.py`](src/verify_gdm_abs_plus_polar_llr.py), [`lean/GdmAbsPlusPolarLlr.lean`](lean/GdmAbsPlusPolarLlr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.10808](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10808)) formalizes Chernikov and Trifonov's efficient LLR-domain decoding of ABS+ polar codes in Lean 4.

## Our Verified Contribution

1. **Universal Subspace-LLR Reliability Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q ABS+ Polar LLR Audit (Python `0/0/0`, `4196b3f5b6d2b083`):** exact rational/integer audit.
