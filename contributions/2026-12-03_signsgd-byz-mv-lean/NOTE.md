# Robust Binary-Compressed Communication in Distributed Learning and the Optimality of SignSGD: Constructive Lean 4 Universal Tight Lower-Bound Match at f=(n-1)/2 & Strict Odd-Worker Robustness Advantage

- **Original Paper:** Hallison Paz, Arthur Danjou, El Mahdi El Mhamdi, [arXiv:2612.02170](https://arxiv.org/abs/2612.02170)
- **Date (UTC):** 2026-12-03T17:03:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e220632745a9e710`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_signsgd_byz_mv.py`](src/verify_signsgd_byz_mv.py), [`lean/SignsgdByzMv.lean`](lean/SignsgdByzMv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hallison Paz, Arthur Danjou, El Mahdi El Mhamdi ([arXiv:2612.02170](https://arxiv.org/abs/2612.02170), *Robust Binary-Compressed Communication in Distributed Learning and the Optimality of SignSGD*) prove SignSGD majority vote achieves optimal Byzantine robustness kappa*(MV) = (n-1)/(n-2f+1) for odd n, matching the universal lower bound f/(n-2f) at f=(n-1)/2.

## Our Verified Contribution

1. **Universal Tight Lower-Bound Match at f=(n-1)/2 & Strict Odd-Worker Robustness Advantage (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Bareilles Robustness Coefficient & Odd-vs-Even Audit (Python `0/0/0`, `e220632745a9e710`):** exact-Q/integer verification.
