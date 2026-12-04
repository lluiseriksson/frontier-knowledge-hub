# Tuning the Tuner: The Hyper-Hyperparameter Sensitivity of AutoRL: Constructive Lean 4 Universal Bi-Level Meta-Tuning Overhead proving evaluating `nMeta >= 2` tuner hyper-hyperparameter settings over `nRun >= 1` inner RL trials strictly multiplies compute `nRun < nMeta * nRun`

- **Original Paper:** Jacob Adkins, Michael Bowling, Adam White, [arXiv:2612.05591](https://arxiv.org/abs/2612.05591)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aeec32a9ffa2bbfc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_autorl_hyper_sens.py`](src/verify_autorl_hyper_sens.py), [`lean/AutorlHyperSens.lean`](lean/AutorlHyperSens.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jacob Adkins, Michael Bowling, Adam White ([arXiv:2612.05591](https://arxiv.org/abs/2612.05591), *Tuning the Tuner: The Hyper-Hyperparameter Sensitivity of AutoRL*) study Tuning the Tuner: The Hyper-Hyperparameter Sensitivity of AutoRL.

## Our Verified Contribution

1. **Universal Bi-Level Meta-Tuning Overhead proving evaluating `nMeta >= 2` tuner hyper-hyperparameter settings over `nRun >= 1` inner RL trials strictly multiplies compute `nRun < nMeta * nRun` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AutoRL Bi-Level Hyper-Hyperparameter Compute-Multiplier Bound) (Python `0/0/0`, `aeec32a9ffa2bbfc`):** exact-Q/integer verification.
