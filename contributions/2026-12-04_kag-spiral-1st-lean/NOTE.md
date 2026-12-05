# Competing spiral periods and first-order transitions in layered kagome magnets: Constructive Lean 4 Universal Spiral-Period Discontinuity proving a first-order transition between long-period spiral `pLong` and short-period spiral `1 <= pShort` (`pShort < pLong`) produces discrete period jump `1 ≤ pLong - pShort`, `pLong - pShort < pLong`, and `(pLong - pShort) + pShort = pLong`.

- **Original Paper:** Vladimir Antropov, [arXiv:2611.40292](https://arxiv.org/abs/2611.40292)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bebef414ec619d53`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kag_spiral_1st.py`](src/verify_kag_spiral_1st.py), [`lean/KagSpiral1st.lean`](lean/KagSpiral1st.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vladimir Antropov ([arXiv:2611.40292](https://arxiv.org/abs/2611.40292), *Competing spiral periods and first-order transitions in layered kagome magnets*) study Competing spiral periods and first-order transitions in layered kagome magnets.

## Our Verified Contribution

1. **Universal Spiral-Period Discontinuity proving a first-order transition between long-period spiral `pLong` and short-period spiral `1 <= pShort` (`pShort < pLong`) produces discrete period jump `1 ≤ pLong - pShort`, `pLong - pShort < pLong`, and `(pLong - pShort) + pShort = pLong`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Layered Kagome-Magnet First-Order Spiral-Period Jump Conservation) (Python `0/0/0`, `bebef414ec619d53`):** exact-Q/integer verification.
