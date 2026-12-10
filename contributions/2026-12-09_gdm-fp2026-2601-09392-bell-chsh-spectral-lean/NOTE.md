# formal-papers-2026: Extension of Fujii-Tsurumaru Formula for Bell-CHSH Spectral Radius (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Bottcher-Spitkovsky), [github:google-deepmind/formal-papers-2026/2601.09392](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.09392)
- **Date (UTC):** 2026-12-10T03:36:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1c68d325895ddcd6`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_bell_chsh_spectral.py`](src/verify_gdm_bell_chsh_spectral.py), [`lean/GdmBellChshSpectral.lean`](lean/GdmBellChshSpectral.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.09392](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.09392)) formalizes Bottcher and Spitkovsky's extension of the Fujii-Tsurumaru spectral radius formula for Bell-CHSH operators in Lean 4.

## Our Verified Contribution

1. **Universal Jordan-Block CHSH Norm Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Bell-CHSH Spectral Audit (Python `0/0/0`, `1c68d325895ddcd6`):** exact rational/integer audit.
