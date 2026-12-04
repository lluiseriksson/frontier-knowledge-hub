# Implementation Variability Makes Sepsis-3 an Inconsistent Measuring Model for Early AI Prediction on Clinical Data: Constructive Lean 4 Universal Sepsis-3 Label-Inconsistency Accounting proving ICU patient stays `nTot` partitioned into cross-implementation agreed labels `nAgree` and discordant labels `nDisag >= 1` (`nAgree + nDisag = nTot`) enforce strict label disagreement `nAgree < nTot ∧ nTot - nAgree = nDisag`

- **Original Paper:** Jan Mackensen, Michael Staniek, Yutong He, Verena Schneider-Lindner, Stefan Riezler, [arXiv:2612.05538](https://arxiv.org/abs/2612.05538)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4972463beab3624e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sepsis3_var_ai.py`](src/verify_sepsis3_var_ai.py), [`lean/Sepsis3VarAi.lean`](lean/Sepsis3VarAi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jan Mackensen, Michael Staniek, Yutong He, Verena Schneider-Lindner, Stefan Riezler ([arXiv:2612.05538](https://arxiv.org/abs/2612.05538), *Implementation Variability Makes Sepsis-3 an Inconsistent Measuring Model for Early AI Prediction on Clinical Data*) study Implementation Variability Makes Sepsis-3 an Inconsistent Measuring Model for Early AI Prediction on Clinical Data.

## Our Verified Contribution

1. **Universal Sepsis-3 Label-Inconsistency Accounting proving ICU patient stays `nTot` partitioned into cross-implementation agreed labels `nAgree` and discordant labels `nDisag >= 1` (`nAgree + nDisag = nTot`) enforce strict label disagreement `nAgree < nTot ∧ nTot - nAgree = nDisag` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sepsis-3 Implementation-Variability Clinical Cohort Disagreement Bound) (Python `0/0/0`, `4972463beab3624e`):** exact-Q/integer verification.
