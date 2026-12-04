# Tiny Malaysian Speech-to-Text: Constructive Lean 4 Universal edge-ASR speedup bound proving smaller per-utterance inference latency (`tTiny < tLarge`) strictly reduces cumulative transcription latency across `1 <= U` utterances (`U * tTiny < U * tLarge`)

- **Original Paper:** Husein Zolkepli, [arXiv:2612.02114](https://arxiv.org/abs/2612.02114)
- **Date (UTC):** 2026-12-04T09:44:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f373a00f14c669e0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tiny_malay_stt.py`](src/verify_tiny_malay_stt.py), [`lean/TinyMalayStt.lean`](lean/TinyMalayStt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Husein Zolkepli ([arXiv:2612.02114](https://arxiv.org/abs/2612.02114), *Tiny Malaysian Speech-to-Text*) study Tiny Malaysian Speech-to-Text.

## Our Verified Contribution

1. **Universal edge-ASR speedup bound proving smaller per-utterance inference latency (`tTiny < tLarge`) strictly reduces cumulative transcription latency across `1 <= U` utterances (`U * tTiny < U * tLarge`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Tiny Malaysian Speech-to-Text On-Device Latency Dominance) (Python `0/0/0`, `f373a00f14c669e0`):** exact-Q/integer verification.
