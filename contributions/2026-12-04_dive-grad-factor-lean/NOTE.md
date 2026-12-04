# Do dive planners keep their own gradient factors? An audit of four open-source decompression codes with Lean-proved endpoint theorems: Constructive Lean 4 Universal Gradient-Factor Ramp Sandwich proving that along ascent depth `0 <= d <= dFirst` with `gfLo <= gfHi`, the integer-scaled gradient factor `gfScaled d = gfHi * dFirst - (gfHi - gfLo) * d` hits exact endpoints `gfScaled 0 = gfHi * dFirst` and `gfScaled dFirst = gfLo * dFirst`, and stays within `[gfLo * dFirst, gfHi * dFirst]`

- **Original Paper:** Hiroki Fukui, [arXiv:2612.05016](https://arxiv.org/abs/2612.05016)
- **Date (UTC):** 2026-12-04T18:59:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e132024b5773edd4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dive_grad_factor.py`](src/verify_dive_grad_factor.py), [`lean/DiveGradFactor.lean`](lean/DiveGradFactor.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hiroki Fukui ([arXiv:2612.05016](https://arxiv.org/abs/2612.05016), *Do dive planners keep their own gradient factors? An audit of four open-source decompression codes with Lean-proved endpoint theorems*) study Do dive planners keep their own gradient factors? An audit of four open-source decompression codes with Lean-proved endpoint theorems.

## Our Verified Contribution

1. **Universal Gradient-Factor Ramp Sandwich proving that along ascent depth `0 <= d <= dFirst` with `gfLo <= gfHi`, the integer-scaled gradient factor `gfScaled d = gfHi * dFirst - (gfHi - gfLo) * d` hits exact endpoints `gfScaled 0 = gfHi * dFirst` and `gfScaled dFirst = gfLo * dFirst`, and stays within `[gfLo * dFirst, gfHi * dFirst]` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Dive-Planner Buhlmann Gradient-Factor Linear Endpoint Interpolation Theorem) (Python `0/0/0`, `e132024b5773edd4`):** exact-Q/integer verification.
