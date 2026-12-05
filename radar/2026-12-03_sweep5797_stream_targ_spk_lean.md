# Sweep #5797 — Listen, Then Resynthesize: Streaming Target Speaker Extraction with Target-Aware Semantic Conditioning: Constructive Lean 4 Universal Streaming Lookahead Latency Monotonicity proving tightening encoder chunk latency `dFast < dSlow` with fixed resynthesis overhead `dRes` strictly cuts end-to-end latency `dFast + dRes < dSlow + dRes` by exact `dSlow - dFast` (`arXiv:2612.05293`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Xu Li, Yanglin Zhang, Mingdong Yu, Zhizheng Wu ([arXiv:2612.05293](https://arxiv.org/abs/2612.05293))
- **Contribution:** `contributions/2026-12-04_stream-targ-spk-lean` (#5621)
- **Verification:** Python `0/0/0` (`d9aed46e4bc29521`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Streaming Lookahead Latency Monotonicity proving tightening encoder chunk latency `dFast < dSlow` with fixed resynthesis overhead `dRes` strictly cuts end-to-end latency `dFast + dRes < dSlow + dRes` by exact `dSlow - dFast` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Streaming Target-Speaker Extraction Latency-Reduction Law) (`0/0/0`):** exact arithmetic audit (`d9aed46e4bc29521`).
