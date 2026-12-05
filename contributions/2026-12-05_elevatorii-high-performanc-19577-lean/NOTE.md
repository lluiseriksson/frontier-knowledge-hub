# ElevatorII: High-Performance Fully-Static Cross-ISA Binary Translation: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Hongyu Chen, James McGowan, Michael Franz, [arXiv:2611.19577](https://arxiv.org/abs/2611.19577)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`339ca42baff13944`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_elevatorii_high_performanc_19577.py`](src/verify_elevatorii_high_performanc_19577.py), [`lean/ElevatoriiHighPerformanc19577.lean`](lean/ElevatoriiHighPerformanc19577.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hongyu Chen, James McGowan, Michael Franz ([arXiv:2611.19577](https://arxiv.org/abs/2611.19577), *ElevatorII: High-Performance Fully-Static Cross-ISA Binary Translation*) present results in cs.CR.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `339ca42baff13944`):** exact rational/integer verification.
