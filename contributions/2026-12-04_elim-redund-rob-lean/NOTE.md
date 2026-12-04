# System-Level Pipeline Architectures for Eliminating Inference and Data Redundancy in Autonomous Robots: Constructive Lean 4 Universal Redundancy-Elimination Savings proving caching `nRed >= 1` duplicated perception-pipeline calls (`nUniq + nRed = nOrig`) strictly lowers per-tick compute `nUniq * cCall < nOrig * cCall` for `cCall >= 1`

- **Original Paper:** Kin Chit Chao, Shu Jui Chang, Di Wu, [arXiv:2612.04953](https://arxiv.org/abs/2612.04953)
- **Date (UTC):** 2026-12-04T18:59:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`743baf89d106705c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_elim_redund_rob.py`](src/verify_elim_redund_rob.py), [`lean/ElimRedundRob.lean`](lean/ElimRedundRob.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kin Chit Chao, Shu Jui Chang, Di Wu ([arXiv:2612.04953](https://arxiv.org/abs/2612.04953), *System-Level Pipeline Architectures for Eliminating Inference and Data Redundancy in Autonomous Robots*) study System-Level Pipeline Architectures for Eliminating Inference and Data Redundancy in Autonomous Robots.

## Our Verified Contribution

1. **Universal Redundancy-Elimination Savings proving caching `nRed >= 1` duplicated perception-pipeline calls (`nUniq + nRed = nOrig`) strictly lowers per-tick compute `nUniq * cCall < nOrig * cCall` for `cCall >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Autonomous-Robot Pipeline Redundant-Inference Elimination Savings Bound) (Python `0/0/0`, `743baf89d106705c`):** exact-Q/integer verification.
