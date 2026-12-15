# formal-papers-2026: Fragility of AI-Based Channel Decoders (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Lei-Jalali-Lau), [github:google-deepmind/formal-papers-2026/2602.01582](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.01582)
- **Date (UTC):** 2026-12-15T02:53:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fa3ae3c0d8bb6685`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_ai_channel_decoder_fragility.py`](src/verify_gdm_ai_channel_decoder_fragility.py), [`lean/GdmAiChannelDecoderFragility.lean`](lean/GdmAiChannelDecoderFragility.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.01582](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.01582)) formalizes Lei, Jalali, and Lau's fragility analysis of AI-based channel decoders under small perturbations in Lean 4.

## Our Verified Contribution

1. **Universal Adversarial-Decoder Robustness Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q AI Channel Decoder Fragility Audit (Python `0/0/0`, `fa3ae3c0d8bb6685`):** exact rational/integer audit.
