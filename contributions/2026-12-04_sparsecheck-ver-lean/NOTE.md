# SparseCheck: Sublinear Verification and Targeted Repair for Long Language-Model Reasoning Traces: Constructive Lean 4 Universal Sublinear-Verification Savings proving checking `k >= 2` sparse anchor checkpoints plus localized repair window `r < k * (k - 1)` on a length-`k * k` reasoning trace strictly beats full linear verification `k + r < k * k`

- **Original Paper:** Huan Li, Kaige Song, Ming Wang, Sijia Song, Jinbo Hao, Ji Sun, [arXiv:2612.05417](https://arxiv.org/abs/2612.05417)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ae1af908f38223d5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sparsecheck_ver.py`](src/verify_sparsecheck_ver.py), [`lean/SparsecheckVer.lean`](lean/SparsecheckVer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Huan Li, Kaige Song, Ming Wang, Sijia Song, Jinbo Hao, Ji Sun ([arXiv:2612.05417](https://arxiv.org/abs/2612.05417), *SparseCheck: Sublinear Verification and Targeted Repair for Long Language-Model Reasoning Traces*) study SparseCheck: Sublinear Verification and Targeted Repair for Long Language-Model Reasoning Traces.

## Our Verified Contribution

1. **Universal Sublinear-Verification Savings proving checking `k >= 2` sparse anchor checkpoints plus localized repair window `r < k * (k - 1)` on a length-`k * k` reasoning trace strictly beats full linear verification `k + r < k * k` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SparseCheck Sublinear Reasoning-Trace Verification Checkpoint Dominance) (Python `0/0/0`, `ae1af908f38223d5`):** exact-Q/integer verification.
