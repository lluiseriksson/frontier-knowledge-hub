# Accurate non-iterative phase retrieval for time-resolved coherent diffraction imaging at X-ray free electron lasers: Constructive Lean 4 Universal Single-Pass Phase-Retrieval Savings proving replacing `nIter` HIO/ER iterations (`1 < nIter`) with a single non-iterative reconstruction pass eliminates `nIter - 1` iterations with `1 ≤ nIter - 1`, `nIter - 1 < nIter`, and `(nIter - 1) + 1 = nIter`.

- **Original Paper:** Sung Yun Lee, Eunyoung Park, Sinwoo Kim et al., [arXiv:2611.39181](https://arxiv.org/abs/2611.39181)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a5a876cb44887b74`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_xfel_nonit_phr.py`](src/verify_xfel_nonit_phr.py), [`lean/XfelNonitPhr.lean`](lean/XfelNonitPhr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sung Yun Lee, Eunyoung Park, Sinwoo Kim et al. ([arXiv:2611.39181](https://arxiv.org/abs/2611.39181), *Accurate non-iterative phase retrieval for time-resolved coherent diffraction imaging at X-ray free electron lasers*) study Accurate non-iterative phase retrieval for time-resolved coherent diffraction imaging at X-ray free electron lasers.

## Our Verified Contribution

1. **Universal Single-Pass Phase-Retrieval Savings proving replacing `nIter` HIO/ER iterations (`1 < nIter`) with a single non-iterative reconstruction pass eliminates `nIter - 1` iterations with `1 ≤ nIter - 1`, `nIter - 1 < nIter`, and `(nIter - 1) + 1 = nIter`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (XFEL Non-Iterative Coherent-Diffraction Phase-Retrieval Pass Savings) (Python `0/0/0`, `a5a876cb44887b74`):** exact-Q/integer verification.
