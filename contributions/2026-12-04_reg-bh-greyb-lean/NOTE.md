# Greybody factors for extremal regular black holes: Constructive Lean 4 Universal Hawking Greybody Unitarity proving greybody transmission factor `tGB <= unit` and effective-potential reflection `unit - tGB` conserve flux `tGB + (unit - tGB) = unit`, reaching transparent blackbody emission iff `tGB = unit`.

- **Original Paper:** Samuel Kováčik, [arXiv:2612.04577](https://arxiv.org/abs/2612.04577)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fa702db009a0790c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_reg_bh_greyb.py`](src/verify_reg_bh_greyb.py), [`lean/RegBhGreyb.lean`](lean/RegBhGreyb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Samuel Kováčik ([arXiv:2612.04577](https://arxiv.org/abs/2612.04577), *Greybody factors for extremal regular black holes*) study Greybody factors for extremal regular black holes.

## Our Verified Contribution

1. **Universal Hawking Greybody Unitarity proving greybody transmission factor `tGB <= unit` and effective-potential reflection `unit - tGB` conserve flux `tGB + (unit - tGB) = unit`, reaching transparent blackbody emission iff `tGB = unit`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Extremal Regular Black-Hole Greybody Transmission-Reflection Unitarity) (Python `0/0/0`, `fa702db009a0790c`):** exact-Q/integer verification.
