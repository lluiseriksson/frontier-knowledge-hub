# EchoChat: An Intelligent Audio SoC Featuring an Ultra-Low Latency, Low-Power Keyword Spotting Accelerator: Constructive Lean 4 Universal streaming KWS latency-reduction theorem (`L(S) = W + (K - 1) * S`, `K ≥ 2`, `S1 < S2`)

- **Original Paper:** Huihong Liang, Longtao Huang, Zhiyi Zeng, Youquan Wang, Dongxuan Jia, Shida Zhong, [arXiv:2612.01391](https://arxiv.org/abs/2612.01391)
- **Date (UTC):** 2026-12-03T22:41:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7c5014a811c58a13`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_echochat_kws_lat.py`](src/verify_echochat_kws_lat.py), [`lean/EchochatKwsLat.lean`](lean/EchochatKwsLat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Huihong Liang, Longtao Huang, Zhiyi Zeng, Youquan Wang, Dongxuan Jia, Shida Zhong ([arXiv:2612.01391](https://arxiv.org/abs/2612.01391), *EchoChat: An Intelligent Audio SoC Featuring an Ultra-Low Latency, Low-Power Keyword Spotting Accelerator*) study EchoChat: An Intelligent Audio SoC Featuring an Ultra-Low Latency, Low-Power Keyword Spotting Accelerator.

## Our Verified Contribution

1. **Universal streaming KWS latency-reduction theorem (`L(S) = W + (K - 1) * S`, `K ≥ 2`, `S1 < S2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`EchoChat` Ultra-Low-Latency KWS Audio SoC: Streaming Frame-Stride Latency Law) (Python `0/0/0`, `7c5014a811c58a13`):** exact-Q/integer verification.
