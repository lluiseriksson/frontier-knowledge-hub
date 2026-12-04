# Sweep #5436 — SPHENE: Rethinking Oblivious ANN Indexes with Differential Privacy: Constructive Lean 4 Universal Oblivious-Bucket Padding Identity proving any two index buckets with true sizes `b1, b2 <= cap` padded with dummy entries `cap - b1`, `cap - b2` expose identical observable volume `b1 + (cap - b1) = b2 + (cap - b2) = cap` (`arXiv:2612.05609`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Xiaoyu Han, Ke Yi ([arXiv:2612.05609](https://arxiv.org/abs/2612.05609))
- **Contribution:** `contributions/2026-12-04_sphene-obliv-ann-lean` (#5272)
- **Verification:** Python `0/0/0` (`bce672178635b963`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Oblivious-Bucket Padding Identity proving any two index buckets with true sizes `b1, b2 <= cap` padded with dummy entries `cap - b1`, `cap - b2` expose identical observable volume `b1 + (cap - b1) = b2 + (cap - b2) = cap` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SPHENE Oblivious DP-ANN Uniform Bucket-Padding Conservation) (`0/0/0`):** exact arithmetic audit (`bce672178635b963`).
