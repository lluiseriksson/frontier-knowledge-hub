# AutoCache: Agentic Search for LLM Prefix Cache Compression: Constructive Lean 4 Universal prefix-caching savings identity proving caching a `P`-token shared prompt prefix across `R >= 1` LLM requests eliminates exact `P * (R - 1)` redundant prefill token evaluations (`P * R - P = P * (R - 1)`)

- **Original Paper:** Chi-Chih Chang, Chien-Yu Lin, Yahya Emara, Ziang Song, Zihao Lin, Xilai Dai, [arXiv:2612.03651](https://arxiv.org/abs/2612.03651)
- **Date (UTC):** 2026-12-04T04:50:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d43101022b636779`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_autocache_kv_pref.py`](src/verify_autocache_kv_pref.py), [`lean/AutocacheKvPref.lean`](lean/AutocacheKvPref.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chi-Chih Chang, Chien-Yu Lin, Yahya Emara, Ziang Song, Zihao Lin, Xilai Dai ([arXiv:2612.03651](https://arxiv.org/abs/2612.03651), *AutoCache: Agentic Search for LLM Prefix Cache Compression*) study AutoCache: Agentic Search for LLM Prefix Cache Compression.

## Our Verified Contribution

1. **Universal prefix-caching savings identity proving caching a `P`-token shared prompt prefix across `R >= 1` LLM requests eliminates exact `P * (R - 1)` redundant prefill token evaluations (`P * R - P = P * (R - 1)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AutoCache LLM Shared-Prefix KV-Cache Prefill-Compute Savings Identity) (Python `0/0/0`, `d43101022b636779`):** exact-Q/integer verification.
