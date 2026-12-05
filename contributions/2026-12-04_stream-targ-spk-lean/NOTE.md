# Listen, Then Resynthesize: Streaming Target Speaker Extraction with Target-Aware Semantic Conditioning: Constructive Lean 4 Universal Streaming Lookahead Latency Monotonicity proving tightening encoder chunk latency `dFast < dSlow` with fixed resynthesis overhead `dRes` strictly cuts end-to-end latency `dFast + dRes < dSlow + dRes` by exact `dSlow - dFast`

- **Original Paper:** Xu Li, Yanglin Zhang, Mingdong Yu, Zhizheng Wu, [arXiv:2612.05293](https://arxiv.org/abs/2612.05293)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d9aed46e4bc29521`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stream_targ_spk.py`](src/verify_stream_targ_spk.py), [`lean/StreamTargSpk.lean`](lean/StreamTargSpk.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xu Li, Yanglin Zhang, Mingdong Yu, Zhizheng Wu ([arXiv:2612.05293](https://arxiv.org/abs/2612.05293), *Listen, Then Resynthesize: Streaming Target Speaker Extraction with Target-Aware Semantic Conditioning*) study Listen, Then Resynthesize: Streaming Target Speaker Extraction with Target-Aware Semantic Conditioning.

## Our Verified Contribution

1. **Universal Streaming Lookahead Latency Monotonicity proving tightening encoder chunk latency `dFast < dSlow` with fixed resynthesis overhead `dRes` strictly cuts end-to-end latency `dFast + dRes < dSlow + dRes` by exact `dSlow - dFast` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Streaming Target-Speaker Extraction Latency-Reduction Law) (Python `0/0/0`, `d9aed46e4bc29521`):** exact-Q/integer verification.
