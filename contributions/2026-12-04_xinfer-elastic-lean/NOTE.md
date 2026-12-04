# xInfer: Elastic Parallelism and Load Balancing for Long-Tail Offline LLM Inference: Constructive Lean 4 Universal 3-Worker Makespan Lower Bound proving that for any token-load assignment `(w1, w2, w3)` summing to `W = w1 + w2 + w3`, the cluster makespan `M = max (max w1 w2) w3` satisfies `W <= 3 * M`

- **Original Paper:** Ao Sun, Yinghao Chen, Shiju Wang, Weilin Zhao, Yuxiang Huang, Chaojun Xiao, Xu Han, Zhiyuan Liu, [arXiv:2612.05145](https://arxiv.org/abs/2612.05145)
- **Date (UTC):** 2026-12-04T19:00:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4fc7b58e94435342`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_xinfer_elastic.py`](src/verify_xinfer_elastic.py), [`lean/XinferElastic.lean`](lean/XinferElastic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ao Sun, Yinghao Chen, Shiju Wang, Weilin Zhao, Yuxiang Huang, Chaojun Xiao, Xu Han, Zhiyuan Liu ([arXiv:2612.05145](https://arxiv.org/abs/2612.05145), *xInfer: Elastic Parallelism and Load Balancing for Long-Tail Offline LLM Inference*) study xInfer: Elastic Parallelism and Load Balancing for Long-Tail Offline LLM Inference.

## Our Verified Contribution

1. **Universal 3-Worker Makespan Lower Bound proving that for any token-load assignment `(w1, w2, w3)` summing to `W = w1 + w2 + w3`, the cluster makespan `M = max (max w1 w2) w3` satisfies `W <= 3 * M` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (xInfer Elastic Offline-LLM Load-Balancing Makespan Lower Bound) (Python `0/0/0`, `4fc7b58e94435342`):** exact-Q/integer verification.
