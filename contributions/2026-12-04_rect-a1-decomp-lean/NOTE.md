# Failure of the $Δ$ condition and uniform $A_1$ decomposition for rectangles: Constructive Lean 4 Universal Rectangular Area Sandwich proving any axis-aligned rectangle with sides `w <= h` brackets its area between the inscribed and circumscribed squares `w * w <= w * h` and `w * h <= h * h`

- **Original Paper:** Morten Nielsen, Hrvoje Sikic, [arXiv:2612.04645](https://arxiv.org/abs/2612.04645)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b1eaf81dd5290035`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rect_a1_decomp.py`](src/verify_rect_a1_decomp.py), [`lean/RectA1Decomp.lean`](lean/RectA1Decomp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Morten Nielsen, Hrvoje Sikic ([arXiv:2612.04645](https://arxiv.org/abs/2612.04645), *Failure of the $Δ$ condition and uniform $A_1$ decomposition for rectangles*) study Failure of the $Δ$ condition and uniform $A_1$ decomposition for rectangles.

## Our Verified Contribution

1. **Universal Rectangular Area Sandwich proving any axis-aligned rectangle with sides `w <= h` brackets its area between the inscribed and circumscribed squares `w * w <= w * h` and `w * h <= h * h` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Rectangular A1-Decomposition Area-Square Sandwich Law) (Python `0/0/0`, `b1eaf81dd5290035`):** exact-Q/integer verification.
