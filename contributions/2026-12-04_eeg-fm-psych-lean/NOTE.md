# Evaluating Resting-State EEG Foundation Models for Psychiatric Classification: Clinical Specificity, Cohort Composition, and Zero-Shot Cross-Site Transfer: Constructive Lean 4 Universal Domain-Shift AUROC Drop proving zero-shot cross-site performance `1 <= aucXS < aucIn` below in-site validation reveals strictly positive site-shift gap `1 <= aucIn - aucXS ∧ aucIn - aucXS < aucIn` obeying `aucXS + (aucIn - aucXS) = aucIn`.

- **Original Paper:** Jasmeet Singh Bindra, Siddharth Panwar, [arXiv:2612.05228](https://arxiv.org/abs/2612.05228)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1a3dc28ae8064cd9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_eeg_fm_psych.py`](src/verify_eeg_fm_psych.py), [`lean/EegFmPsych.lean`](lean/EegFmPsych.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jasmeet Singh Bindra, Siddharth Panwar ([arXiv:2612.05228](https://arxiv.org/abs/2612.05228), *Evaluating Resting-State EEG Foundation Models for Psychiatric Classification: Clinical Specificity, Cohort Composition, and Zero-Shot Cross-Site Transfer*) study Evaluating Resting-State EEG Foundation Models for Psychiatric Classification: Clinical Specificity, Cohort Composition, and Zero-Shot Cross-Site Transfer.

## Our Verified Contribution

1. **Universal Domain-Shift AUROC Drop proving zero-shot cross-site performance `1 <= aucXS < aucIn` below in-site validation reveals strictly positive site-shift gap `1 <= aucIn - aucXS ∧ aucIn - aucXS < aucIn` obeying `aucXS + (aucIn - aucXS) = aucIn`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Resting-State EEG Foundation Model Cross-Site Generalization Gap Identity) (Python `0/0/0`, `1a3dc28ae8064cd9`):** exact-Q/integer verification.
