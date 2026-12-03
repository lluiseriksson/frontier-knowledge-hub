# A local knockoff filter for controlling the boundary false discovery rate: Constructive Lean 4 Universal Piggybacking Separation (FDP <= 1/10 yet bFDP = 1) & Null W-Statistic Sign-Flip Involution

- **Original Paper:** Jake A. Soloff, [arXiv:2612.00666](https://arxiv.org/abs/2612.00666)
- **Date (UTC):** 2026-12-03T17:03:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4fa627a7404f23e7`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_local_knockoff_bfdr.py`](src/verify_local_knockoff_bfdr.py), [`lean/LocalKnockoffBfdr.lean`](lean/LocalKnockoffBfdr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jake A. Soloff ([arXiv:2612.00666](https://arxiv.org/abs/2612.00666), *A local knockoff filter for controlling the boundary false discovery rate*) introduce a local knockoff filter controlling boundary FDR using null W-statistic sign-flip symmetry, preventing weak nulls from piggybacking on strong discoveries.

## Our Verified Contribution

1. **Universal Piggybacking Separation (FDP <= 1/10 yet bFDP = 1) & Null W-Statistic Sign-Flip Involution (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Piggybacking & Sign-Flip Symmetry Audit (Python `0/0/0`, `4fa627a7404f23e7`):** exact-Q/integer verification.
