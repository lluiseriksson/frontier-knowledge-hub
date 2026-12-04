# A Controlled Experiment on the Effects of Formal Specifications in Software Quality: Constructive Lean 4 Universal Multi-Module Defect Savings proving lower per-module defect count under formal specification (`dForm < dInf`) across `m >= 1` software modules strictly cuts aggregate defects `m * dForm < m * dInf` by exact `m * (dInf - dForm)`

- **Original Paper:** Maximiliano Cristiá, Alfredo Capozucca, Federico Stizza, [arXiv:2612.05632](https://arxiv.org/abs/2612.05632)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`61844c8abf6a47d0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_formal_spec_sq.py`](src/verify_formal_spec_sq.py), [`lean/FormalSpecSq.lean`](lean/FormalSpecSq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Maximiliano Cristiá, Alfredo Capozucca, Federico Stizza ([arXiv:2612.05632](https://arxiv.org/abs/2612.05632), *A Controlled Experiment on the Effects of Formal Specifications in Software Quality*) study A Controlled Experiment on the Effects of Formal Specifications in Software Quality.

## Our Verified Contribution

1. **Universal Multi-Module Defect Savings proving lower per-module defect count under formal specification (`dForm < dInf`) across `m >= 1` software modules strictly cuts aggregate defects `m * dForm < m * dInf` by exact `m * (dInf - dForm)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Formal-Specification Controlled Defect-Density Reduction Bound) (Python `0/0/0`, `61844c8abf6a47d0`):** exact-Q/integer verification.
