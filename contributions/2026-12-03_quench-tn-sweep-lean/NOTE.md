# Solving quench dynamics one sweep at a time: an efficient algorithm for computing expectation values: Constructive Lean 4 Universal Inductive Linear-in-L Spatial-Sweep vs Exponential Hilbert-Space Cost Dominance (L*64 < 2^L)

- **Original Paper:** Stefano Carignano, Jacopo De Nardis, Luca Tagliacozzo, [arXiv:2612.02594](https://arxiv.org/abs/2612.02594)
- **Date (UTC):** 2026-12-03T21:00:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`02e175067b88dfb8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quench_tn_sweep.py`](src/verify_quench_tn_sweep.py), [`lean/QuenchTnSweep.lean`](lean/QuenchTnSweep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Stefano Carignano, Jacopo De Nardis, Luca Tagliacozzo ([arXiv:2612.02594](https://arxiv.org/abs/2612.02594), *Solving quench dynamics one sweep at a time: an efficient algorithm for computing expectation values*) compute post-quench local expectation values efficiently by contracting the 2D space-time tensor network spatially in one sweep.

## Our Verified Contribution

1. **Universal Inductive Linear-in-L Spatial-Sweep vs Exponential Hilbert-Space Cost Dominance (L*64 < 2^L) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer Spatial Bond Cost vs 2^L Scaling Audit (Python `0/0/0`, `02e175067b88dfb8`):** exact-Q/integer verification.
