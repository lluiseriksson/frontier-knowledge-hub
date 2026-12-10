# formal-papers-2026: Latent Space Inference via Paired Autoencoders (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Hart-Peters et al.), [github:google-deepmind/formal-papers-2026/2601.11397](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11397)
- **Date (UTC):** 2026-12-10T16:29:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b3accf0f0247e7ed`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_paired_autoencoder_latent.py`](src/verify_gdm_paired_autoencoder_latent.py), [`lean/GdmPairedAutoencoderLatent.lean`](lean/GdmPairedAutoencoderLatent.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.11397](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11397)) formalizes Hart, Peters et al.'s paired autoencoder latent space inference framework in Lean 4.

## Our Verified Contribution

1. **Universal Paired-Latent Invertible Reconstruction Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Paired Autoencoder Latent Audit (Python `0/0/0`, `b3accf0f0247e7ed`):** exact rational/integer audit.
