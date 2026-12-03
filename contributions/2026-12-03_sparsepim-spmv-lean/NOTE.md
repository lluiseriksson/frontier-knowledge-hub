# SparsePIM+: Accelerating SpMV on HBM-based PIM via logic-die accumulators with opportunistic TSV utilization: Constructive Lean 4 Universal sparse-SpMV work-reduction theorem (`nnz < M * N`)

- **Original Paper:** Taewoon Kang, Namhun Kim, Geonwoo Choi, Taeweon Suh, Gunjae Koo, [arXiv:2612.04170](https://arxiv.org/abs/2612.04170)
- **Date (UTC):** 2026-12-03T22:41:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2a5dce3711592984`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sparsepim_spmv.py`](src/verify_sparsepim_spmv.py), [`lean/SparsepimSpmv.lean`](lean/SparsepimSpmv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Taewoon Kang, Namhun Kim, Geonwoo Choi, Taeweon Suh, Gunjae Koo ([arXiv:2612.04170](https://arxiv.org/abs/2612.04170), *SparsePIM+: Accelerating SpMV on HBM-based PIM via logic-die accumulators with opportunistic TSV utilization*) study SparsePIM+: Accelerating SpMV on HBM-based PIM via logic-die accumulators with opportunistic TSV utilization.

## Our Verified Contribution

1. **Universal sparse-SpMV work-reduction theorem (`nnz < M * N`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`SparsePIM+` HBM SpMV Accelerator: Sparse-Work Reduction & Zero-MAC Elimination) (Python `0/0/0`, `2a5dce3711592984`):** exact-Q/integer verification.
