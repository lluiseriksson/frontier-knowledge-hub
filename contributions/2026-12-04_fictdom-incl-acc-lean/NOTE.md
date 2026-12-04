# Improving the accuracy of the fictitious domain method in domains with embedded inclusions: Constructive Lean 4 Universal Embedded-Inclusion Accuracy Improvement proving positive interface-correction gain `gain >= 1` with `eImp + gain = eStd` yields `eImp < eStd`

- **Original Paper:** Gregorio Casella, Francesco Regazzoni, [arXiv:2612.00346](https://arxiv.org/abs/2612.00346)
- **Date (UTC):** 2026-12-04T12:06:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ea06d328377d6578`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fictdom_incl_acc.py`](src/verify_fictdom_incl_acc.py), [`lean/FictdomInclAcc.lean`](lean/FictdomInclAcc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gregorio Casella, Francesco Regazzoni ([arXiv:2612.00346](https://arxiv.org/abs/2612.00346), *Improving the accuracy of the fictitious domain method in domains with embedded inclusions*) study Improving the accuracy of the fictitious domain method in domains with embedded inclusions.

## Our Verified Contribution

1. **Universal Embedded-Inclusion Accuracy Improvement proving positive interface-correction gain `gain >= 1` with `eImp + gain = eStd` yields `eImp < eStd` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fictitious Domain Embedded-Inclusion Error Reduction Bound) (Python `0/0/0`, `ea06d328377d6578`):** exact-Q/integer verification.
