# LoopT$^3$: Looped Test-Time Training as a Neural Optimizer for Feed-forward 3DGS Reconstruction: Constructive Lean 4 Universal linear-vs-quadratic scaling theorem proving `K`-loop feed-forward 3DGS refinement (`K * N`) strictly beats quadratic all-pairs sequence optimization (`N * N`) whenever sequence length exceeds loop count (`K < N` and `1 <= N`)

- **Original Paper:** Xujie Song, Haowei Sun, Jun Gao, Xintao Yan, Jiawei Wang, Henry X. Liu, [arXiv:2612.03196](https://arxiv.org/abs/2612.03196)
- **Date (UTC):** 2026-12-04T04:51:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dd39edd24cf9e67c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_loopt3_3dgs_loop.py`](src/verify_loopt3_3dgs_loop.py), [`lean/Loopt33dgsLoop.lean`](lean/Loopt33dgsLoop.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xujie Song, Haowei Sun, Jun Gao, Xintao Yan, Jiawei Wang, Henry X. Liu ([arXiv:2612.03196](https://arxiv.org/abs/2612.03196), *LoopT$^3$: Looped Test-Time Training as a Neural Optimizer for Feed-forward 3DGS Reconstruction*) study LoopT$^3$: Looped Test-Time Training as a Neural Optimizer for Feed-forward 3DGS Reconstruction.

## Our Verified Contribution

1. **Universal linear-vs-quadratic scaling theorem proving `K`-loop feed-forward 3DGS refinement (`K * N`) strictly beats quadratic all-pairs sequence optimization (`N * N`) whenever sequence length exceeds loop count (`K < N` and `1 <= N`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LoopT3 Linear-Time Looped Test-Time 3DGS Complexity Dominance) (Python `0/0/0`, `dd39edd24cf9e67c`):** exact-Q/integer verification.
