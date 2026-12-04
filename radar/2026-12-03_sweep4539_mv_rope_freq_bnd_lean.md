# Sweep #4539 — Revisiting Rotary Frequencies for Multi-View Attention: Constructive Lean 4 Universal Rotary-Pair Head-Dimension Bound proving `kPairs >= 1` complex rotary frequency planes occupying `dHead = 2 * kPairs` satisfy `kPairs < dHead` (`arXiv:2612.00223`)

- **Date (UTC):** 2026-12-04T12:06:22Z
- **Original author(s):** Tianhan Xu, Tatsuya Harada ([arXiv:2612.00223](https://arxiv.org/abs/2612.00223))
- **Contribution:** `contributions/2026-12-04_mv-rope-freq-bnd-lean` (#4436)
- **Verification:** Python `0/0/0` (`e8b9dc50916111b0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Rotary-Pair Head-Dimension Bound proving `kPairs >= 1` complex rotary frequency planes occupying `dHead = 2 * kPairs` satisfy `kPairs < dHead` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Multi-View RoPE Frequency-Pair Dimension Conservation) (`0/0/0`):** exact arithmetic audit (`e8b9dc50916111b0`).
