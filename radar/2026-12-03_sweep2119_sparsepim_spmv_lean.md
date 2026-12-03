# Sweep #2119 — SparsePIM+: Accelerating SpMV on HBM-based PIM via logic-die accumulators with opportunistic TSV utilization: Constructive Lean 4 Universal sparse-SpMV work-reduction theorem (`nnz < M * N`) (`arXiv:2612.04170`)

- **Date (UTC):** 2026-12-03T22:41:14Z
- **Original author(s):** Taewoon Kang, Namhun Kim, Geonwoo Choi, Taeweon Suh, Gunjae Koo ([arXiv:2612.04170](https://arxiv.org/abs/2612.04170))
- **Contribution:** `contributions/2026-12-03_sparsepim-spmv-lean` (#2050)
- **Verification:** Python `0/0/0` (`2a5dce3711592984`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal sparse-SpMV work-reduction theorem (`nnz < M * N`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (`SparsePIM+` HBM SpMV Accelerator: Sparse-Work Reduction & Zero-MAC Elimination) (`0/0/0`):** exact arithmetic audit (`2a5dce3711592984`).
