# Sweep #4246 — Where Greedy Evaluation Noise Comes From: Request Order, Compile Cache, Device, and Server State in vLLM on Blackwell GPUs: Constructive Lean 4 Universal greedy-repeatability audit proving whenever `1 <= f` request-order/cache-induced flips occur across `d + f` greedy runs, exact repeatability strictly trails total runs (`d < d + f` and `(d + f) - d = f`) (`arXiv:2612.01085`)

- **Date (UTC):** 2026-12-04T12:05:16Z
- **Original author(s):** Stephen J. Ronan MD ([arXiv:2612.01085](https://arxiv.org/abs/2612.01085))
- **Contribution:** `contributions/2026-12-04_vllm-greedy-drift-lean` (#4143)
- **Verification:** Python `0/0/0` (`9463b8291c2250ef`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal greedy-repeatability audit proving whenever `1 <= f` request-order/cache-induced flips occur across `d + f` greedy runs, exact repeatability strictly trails total runs (`d < d + f` and `(d + f) - d = f`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (vLLM Greedy-Decoding Non-Determinism Flip-Rate Partition) (`0/0/0`):** exact arithmetic audit (`9463b8291c2250ef`).
