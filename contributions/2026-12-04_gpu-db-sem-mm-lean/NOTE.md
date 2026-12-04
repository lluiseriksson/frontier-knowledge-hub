# Extending GPU Databases with Semantic Queries over Multimodal Data: Constructive Lean 4 Universal Relational-Pushdown Semantic Savings proving filtering out `nFilt >= 1` rows before invoking an expensive multimodal GPU semantic operator (`nKept + nFilt = nRows`, `1 <= cSem`) strictly reduces operator cost `nKept * cSem < nRows * cSem`

- **Original Paper:** Rathijit Sen, Matteo Interlandi, [arXiv:2612.05153](https://arxiv.org/abs/2612.05153)
- **Date (UTC):** 2026-12-04T19:00:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`78cfb9d15799349e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gpu_db_sem_mm.py`](src/verify_gpu_db_sem_mm.py), [`lean/GpuDbSemMm.lean`](lean/GpuDbSemMm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rathijit Sen, Matteo Interlandi ([arXiv:2612.05153](https://arxiv.org/abs/2612.05153), *Extending GPU Databases with Semantic Queries over Multimodal Data*) study Extending GPU Databases with Semantic Queries over Multimodal Data.

## Our Verified Contribution

1. **Universal Relational-Pushdown Semantic Savings proving filtering out `nFilt >= 1` rows before invoking an expensive multimodal GPU semantic operator (`nKept + nFilt = nRows`, `1 <= cSem`) strictly reduces operator cost `nKept * cSem < nRows * cSem` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GPU Multimodal Semantic Database Predicate-Pushdown Inference Savings) (Python `0/0/0`, `78cfb9d15799349e`):** exact-Q/integer verification.
