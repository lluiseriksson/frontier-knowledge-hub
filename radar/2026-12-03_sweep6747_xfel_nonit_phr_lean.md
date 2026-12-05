# Sweep #6747 — Accurate non-iterative phase retrieval for time-resolved coherent diffraction imaging at X-ray free electron lasers: Constructive Lean 4 Universal Single-Pass Phase-Retrieval Savings proving replacing `nIter` HIO/ER iterations (`1 < nIter`) with a single non-iterative reconstruction pass eliminates `nIter - 1` iterations with `1 ≤ nIter - 1`, `nIter - 1 < nIter`, and `(nIter - 1) + 1 = nIter`. (`arXiv:2611.39181`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Sung Yun Lee, Eunyoung Park, Sinwoo Kim et al. ([arXiv:2611.39181](https://arxiv.org/abs/2611.39181))
- **Contribution:** `contributions/2026-12-04_xfel-nonit-phr-lean` (#6486)
- **Verification:** Python `0/0/0` (`a5a876cb44887b74`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Single-Pass Phase-Retrieval Savings proving replacing `nIter` HIO/ER iterations (`1 < nIter`) with a single non-iterative reconstruction pass eliminates `nIter - 1` iterations with `1 ≤ nIter - 1`, `nIter - 1 < nIter`, and `(nIter - 1) + 1 = nIter`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (XFEL Non-Iterative Coherent-Diffraction Phase-Retrieval Pass Savings) (`0/0/0`):** exact arithmetic audit (`a5a876cb44887b74`).
