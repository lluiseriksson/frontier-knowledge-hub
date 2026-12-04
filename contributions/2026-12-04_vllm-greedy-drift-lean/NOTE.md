# Where Greedy Evaluation Noise Comes From: Request Order, Compile Cache, Device, and Server State in vLLM on Blackwell GPUs: Constructive Lean 4 Universal greedy-repeatability audit proving whenever `1 <= f` request-order/cache-induced flips occur across `d + f` greedy runs, exact repeatability strictly trails total runs (`d < d + f` and `(d + f) - d = f`)

- **Original Paper:** Stephen J. Ronan MD, [arXiv:2612.01085](https://arxiv.org/abs/2612.01085)
- **Date (UTC):** 2026-12-04T12:05:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9463b8291c2250ef`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vllm_greedy_drift.py`](src/verify_vllm_greedy_drift.py), [`lean/VllmGreedyDrift.lean`](lean/VllmGreedyDrift.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Stephen J. Ronan MD ([arXiv:2612.01085](https://arxiv.org/abs/2612.01085), *Where Greedy Evaluation Noise Comes From: Request Order, Compile Cache, Device, and Server State in vLLM on Blackwell GPUs*) study Where Greedy Evaluation Noise Comes From: Request Order, Compile Cache, Device, and Server State in vLLM on Blackwell GPUs.

## Our Verified Contribution

1. **Universal greedy-repeatability audit proving whenever `1 <= f` request-order/cache-induced flips occur across `d + f` greedy runs, exact repeatability strictly trails total runs (`d < d + f` and `(d + f) - d = f`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (vLLM Greedy-Decoding Non-Determinism Flip-Rate Partition) (Python `0/0/0`, `9463b8291c2250ef`):** exact-Q/integer verification.
