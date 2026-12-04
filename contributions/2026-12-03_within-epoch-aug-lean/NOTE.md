# Within-Epoch Augmentation Schedules as a Search Space: Constructive Lean 4 Universal schedule-space growth bound proving partitioning an epoch into 3 independent augmentation phases over `k >= 2` operations strictly expands stationary policy count `k < k * k * k`

- **Original Paper:** Usha Shrestha, Radu Timofte, Dmitry Ignatov, [arXiv:2612.03939](https://arxiv.org/abs/2612.03939)
- **Date (UTC):** 2026-12-04T04:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7860e991a95f7ac0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_within_epoch_aug.py`](src/verify_within_epoch_aug.py), [`lean/WithinEpochAug.lean`](lean/WithinEpochAug.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Usha Shrestha, Radu Timofte, Dmitry Ignatov ([arXiv:2612.03939](https://arxiv.org/abs/2612.03939), *Within-Epoch Augmentation Schedules as a Search Space*) study Within-Epoch Augmentation Schedules as a Search Space.

## Our Verified Contribution

1. **Universal schedule-space growth bound proving partitioning an epoch into 3 independent augmentation phases over `k >= 2` operations strictly expands stationary policy count `k < k * k * k` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Within-Epoch Multi-Stage Augmentation Schedule Search-Space Expansion) (Python `0/0/0`, `7860e991a95f7ac0`):** exact-Q/integer verification.
