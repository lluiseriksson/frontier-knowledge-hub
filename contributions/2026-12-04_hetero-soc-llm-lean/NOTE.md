# Optimizing LLM Inference on Heterogeneous Edge SoCs with Operator-Level Controls: Constructive Lean 4 Universal 3-Engine Parallel Speedup Envelope proving concurrent CPU/GPU/NPU execution (`1 <= tC, tG, tN`) satisfies strict makespan reduction `max tC (max tG tN) < tC + tG + tN` and Graham bound `tC + tG + tN <= 3 * max tC (max tG tN)`

- **Original Paper:** Hanzhang Ma, Qianjun Zheng, Bohua Zou, Debayan Roy, Sudeep Kanav, Binqi Sun, Lin Wang, Yutao Liu, [arXiv:2612.05714](https://arxiv.org/abs/2612.05714)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0f5f94b41ba42283`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hetero_soc_llm.py`](src/verify_hetero_soc_llm.py), [`lean/HeteroSocLlm.lean`](lean/HeteroSocLlm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hanzhang Ma, Qianjun Zheng, Bohua Zou, Debayan Roy, Sudeep Kanav, Binqi Sun, Lin Wang, Yutao Liu ([arXiv:2612.05714](https://arxiv.org/abs/2612.05714), *Optimizing LLM Inference on Heterogeneous Edge SoCs with Operator-Level Controls*) study Optimizing LLM Inference on Heterogeneous Edge SoCs with Operator-Level Controls.

## Our Verified Contribution

1. **Universal 3-Engine Parallel Speedup Envelope proving concurrent CPU/GPU/NPU execution (`1 <= tC, tG, tN`) satisfies strict makespan reduction `max tC (max tG tN) < tC + tG + tN` and Graham bound `tC + tG + tN <= 3 * max tC (max tG tN)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Heterogeneous Edge-SoC Parallel Operator Makespan Envelope) (Python `0/0/0`, `0f5f94b41ba42283`):** exact-Q/integer verification.
