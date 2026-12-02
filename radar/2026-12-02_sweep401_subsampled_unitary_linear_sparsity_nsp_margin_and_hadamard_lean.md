# Sweep #401 — Linear Sparsity for Subsampled Unitary Matrices: Constructive Lean 4 Quantitative (1/3)-NSP Margin, Dyadic Batch Budget & Walsh-Hadamard H_8/H_16 Audit (`arXiv:2612.01557`)

- **Date (UTC):** 2026-12-02T19:13:44Z
- **Original author(s):** Zirui Chen, Yongsheng Zhang, Yifei Ji, Zhen Dong & Weijian Liu ([arXiv:2612.01557](https://arxiv.org/abs/2612.01557))
- **Contribution:** `contributions/2026-12-02_subsampled-unitary-linear-sparsity-nsp-margin-and-hadamard-lean` (#383)
- **Verification:** Python `0/0/0` (`3baa33ac045da9f0`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`4/4`, `0 Classical.choice`):** proves quantitative `(1/3)`-NSP implies strict Basis Pursuit recovery with explicit `l_1` margin `||x+h||_1 >= ||x||_1 + (1/3)||h||_1` (`eq:nsp`), proves the exact dyadic batch-probability sum `< a` (`le:approx`), certifies `H_8 H_8^T = 8 I_8` (`B = 1`), and proves universal `1/4 <= 1/3` NSP on the 2D nullspace of 6-of-8 `H_8`.
  - **Pure-`Q` Exact Audit:** verifies `H_8, H_16` unitarity and `640` exact rational NSP + BP margin instances.
