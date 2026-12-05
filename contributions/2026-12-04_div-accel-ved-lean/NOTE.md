# Divide and Accelerate: Exploiting Source-Target Asymmetry for Efficient Video Editing: Constructive Lean 4 Universal Asymmetric Video-Edit Savings proving updating only `kEd < nTot` target-edited frames at `c >= 1` cost/frame strictly beats full-clip re-synthesis `kEd * c < nTot * c` by exact cached savings `(nTot - kEd) * c`

- **Original Paper:** Hao Phung, Matan Levy, Kfir Aberman, Hadar Averbuch-Elor, [arXiv:2612.06310](https://arxiv.org/abs/2612.06310)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`48fec4030f801d30`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_div_accel_ved.py`](src/verify_div_accel_ved.py), [`lean/DivAccelVed.lean`](lean/DivAccelVed.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hao Phung, Matan Levy, Kfir Aberman, Hadar Averbuch-Elor ([arXiv:2612.06310](https://arxiv.org/abs/2612.06310), *Divide and Accelerate: Exploiting Source-Target Asymmetry for Efficient Video Editing*) study Divide and Accelerate: Exploiting Source-Target Asymmetry for Efficient Video Editing.

## Our Verified Contribution

1. **Universal Asymmetric Video-Edit Savings proving updating only `kEd < nTot` target-edited frames at `c >= 1` cost/frame strictly beats full-clip re-synthesis `kEd * c < nTot * c` by exact cached savings `(nTot - kEd) * c` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Divide-and-Accelerate Asymmetric Video-Editing Frame-Recomputation Savings) (Python `0/0/0`, `48fec4030f801d30`):** exact-Q/integer verification.
