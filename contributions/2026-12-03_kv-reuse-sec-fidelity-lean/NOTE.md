# Fast but Forgetful: Cross-Agent KV Reuse Breaks Decision Fidelity in LLM Security Review: Constructive Lean 4 Universal Directional Vulnerability-Silencing Recall-Drop Theorem & Zero-Axiom Speedup-vs-Fidelity Separation

- **Original Paper:** Gurjot Singh, Shreyas Mahajan, Ishpuneet Singh, Maninder Singh, [arXiv:2612.03697](https://arxiv.org/abs/2612.03697)
- **Date (UTC):** 2026-12-03T17:03:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0b0b8545802d713f`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_kv_reuse_sec_fidelity.py`](src/verify_kv_reuse_sec_fidelity.py), [`lean/KvReuseSecFidelity.lean`](lean/KvReuseSecFidelity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gurjot Singh, Shreyas Mahajan, Ishpuneet Singh, Maninder Singh ([arXiv:2612.03697](https://arxiv.org/abs/2612.03697), *Fast but Forgetful: Cross-Agent KV Reuse Breaks Decision Fidelity in LLM Security Review*) show KV cache reuse achieves 2.52x TTFT speedup while silencing 21.7%-89.5% of dense vulnerability detections vs <= 5.3% new findings.

## Our Verified Contribution

1. **Universal Directional Vulnerability-Silencing Recall-Drop Theorem & Zero-Axiom Speedup-vs-Fidelity Separation (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Directional >4x False-Negative Skew Audit (Python `0/0/0`, `0b0b8545802d713f`):** exact-Q/integer verification.
