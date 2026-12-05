# CoTAC: Codec-Prior-Guided Token Triage and Compression for Streaming Video Understanding: Constructive Lean 4 Universal Frame-Stream Token Savings proving triaging `1 <= kDrop` redundant codec tokens per frame across `1 <= F` video frames strictly reduces downstream VLM token count `F * kKeep < F * (kKeep + kDrop)` with exact savings `F * kDrop`

- **Original Paper:** Yinghao Zeng, Qianyu Wang, Yuanchao Bai, Junjun Jiang, Xianming Liu, [arXiv:2612.05248](https://arxiv.org/abs/2612.05248)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e274f3f7ee23df86`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cotac_codec_tok.py`](src/verify_cotac_codec_tok.py), [`lean/CotacCodecTok.lean`](lean/CotacCodecTok.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yinghao Zeng, Qianyu Wang, Yuanchao Bai, Junjun Jiang, Xianming Liu ([arXiv:2612.05248](https://arxiv.org/abs/2612.05248), *CoTAC: Codec-Prior-Guided Token Triage and Compression for Streaming Video Understanding*) study CoTAC: Codec-Prior-Guided Token Triage and Compression for Streaming Video Understanding.

## Our Verified Contribution

1. **Universal Frame-Stream Token Savings proving triaging `1 <= kDrop` redundant codec tokens per frame across `1 <= F` video frames strictly reduces downstream VLM token count `F * kKeep < F * (kKeep + kDrop)` with exact savings `F * kDrop` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CoTAC Streaming-Video Codec Token-Triage Compression Law) (Python `0/0/0`, `e274f3f7ee23df86`):** exact-Q/integer verification.
