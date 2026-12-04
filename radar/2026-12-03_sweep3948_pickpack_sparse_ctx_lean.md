# Sweep #3948 — PickPack: Scaling Context Extension To Millions Of Tokens With Sparse Attention: Constructive Lean 4 Universal sparse-context speedup proving attending only to top packed context blocks (`kBlk < nCtx`) strictly reduces attention work across `1 <= Q` query tokens (`Q * kBlk < Q * nCtx`) (`arXiv:2612.01902`)

- **Date (UTC):** 2026-12-04T09:44:40Z
- **Original author(s):** Kumar Krishna Agrawal, Vihaan Thaker, Keshaw Ranjan, Prithvi Dixit, Aditya Desai ([arXiv:2612.01902](https://arxiv.org/abs/2612.01902))
- **Contribution:** `contributions/2026-12-04_pickpack-sparse-ctx-lean` (#3848)
- **Verification:** Python `0/0/0` (`b23afa143117ffbe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal sparse-context speedup proving attending only to top packed context blocks (`kBlk < nCtx`) strictly reduces attention work across `1 <= Q` query tokens (`Q * kBlk < Q * nCtx`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (PickPack Million-Token Sparse-Attention Block-Selection Dominance) (`0/0/0`):** exact arithmetic audit (`b23afa143117ffbe`).
