# Sweep #3075 — AutoCache: Agentic Search for LLM Prefix Cache Compression: Constructive Lean 4 Universal prefix-caching savings identity proving caching a `P`-token shared prompt prefix across `R >= 1` LLM requests eliminates exact `P * (R - 1)` redundant prefill token evaluations (`P * R - P = P * (R - 1)`) (`arXiv:2612.03651`)

- **Date (UTC):** 2026-12-04T04:50:57Z
- **Original author(s):** Chi-Chih Chang, Chien-Yu Lin, Yahya Emara, Ziang Song, Zihao Lin, Xilai Dai ([arXiv:2612.03651](https://arxiv.org/abs/2612.03651))
- **Contribution:** `contributions/2026-12-03_autocache-kv-pref-lean` (#2984)
- **Verification:** Python `0/0/0` (`d43101022b636779`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal prefix-caching savings identity proving caching a `P`-token shared prompt prefix across `R >= 1` LLM requests eliminates exact `P * (R - 1)` redundant prefill token evaluations (`P * R - P = P * (R - 1)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (AutoCache LLM Shared-Prefix KV-Cache Prefill-Compute Savings Identity) (`0/0/0`):** exact arithmetic audit (`d43101022b636779`).
