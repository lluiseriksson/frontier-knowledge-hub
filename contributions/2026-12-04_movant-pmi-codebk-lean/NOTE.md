# Movable Antennas in FDD MIMO Systems: PMI Codebook Design Toward 3GPP Standardization: Constructive Lean 4 Universal PMI-plus-Position Feedback Bit Partition proving positive antenna-position feedback `bPos >= 1` with `bPmi + bPos = bTot` satisfies `bPmi < bTot`

- **Original Paper:** Boyu Ning, Changhao Liu, Zheng Lin, Weidong Mei, Emil Bj{ö}rnson, [arXiv:2612.00428](https://arxiv.org/abs/2612.00428)
- **Date (UTC):** 2026-12-04T12:06:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d44038c4b8354d04`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_movant_pmi_codebk.py`](src/verify_movant_pmi_codebk.py), [`lean/MovantPmiCodebk.lean`](lean/MovantPmiCodebk.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Boyu Ning, Changhao Liu, Zheng Lin, Weidong Mei, Emil Bj{ö}rnson ([arXiv:2612.00428](https://arxiv.org/abs/2612.00428), *Movable Antennas in FDD MIMO Systems: PMI Codebook Design Toward 3GPP Standardization*) study Movable Antennas in FDD MIMO Systems: PMI Codebook Design Toward 3GPP Standardization.

## Our Verified Contribution

1. **Universal PMI-plus-Position Feedback Bit Partition proving positive antenna-position feedback `bPos >= 1` with `bPmi + bPos = bTot` satisfies `bPmi < bTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Movable-Antenna FDD MIMO PMI Codebook Bit-Budget Bound) (Python `0/0/0`, `d44038c4b8354d04`):** exact-Q/integer verification.
