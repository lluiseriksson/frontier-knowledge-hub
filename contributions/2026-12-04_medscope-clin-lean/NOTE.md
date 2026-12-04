# MedScope: Structured Clinical Optimization through Preference Estimation: Constructive Lean 4 Universal Clinical-Preference Transitivity proving strict treatment utility orderings `uC < uB` and `uB < uA` enforce `uC < uA` and exact additive utility margin `(uA - uB) + (uB - uC) = uA - uC`

- **Original Paper:** Ali Karkehabadi, Jamshid Hassanpour, Rayhaneh Shabani Nia, Houman Homayoun, Avesta Sasan, [arXiv:2612.05235](https://arxiv.org/abs/2612.05235)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`56c23915b5405bb6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_medscope_clin.py`](src/verify_medscope_clin.py), [`lean/MedscopeClin.lean`](lean/MedscopeClin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ali Karkehabadi, Jamshid Hassanpour, Rayhaneh Shabani Nia, Houman Homayoun, Avesta Sasan ([arXiv:2612.05235](https://arxiv.org/abs/2612.05235), *MedScope: Structured Clinical Optimization through Preference Estimation*) study MedScope: Structured Clinical Optimization through Preference Estimation.

## Our Verified Contribution

1. **Universal Clinical-Preference Transitivity proving strict treatment utility orderings `uC < uB` and `uB < uA` enforce `uC < uA` and exact additive utility margin `(uA - uB) + (uB - uC) = uA - uC` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MedScope Clinical Preference-Estimation Strict Utility-Order Transitivity) (Python `0/0/0`, `56c23915b5405bb6`):** exact-Q/integer verification.
