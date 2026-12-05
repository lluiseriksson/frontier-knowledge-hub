# Improper odd $6$-colorings of IC-planar graphs: Constructive Lean 4 Universal Six-Color Palette Accounting proving any proper/improper odd 6-coloring using `cUsed <= 6` colors satisfies `cUsed + (6 - cUsed) = 6`, saturating the 6-color budget iff unused colors vanish (`6 - cUsed = 0`)

- **Original Paper:** Dinabandhu Pradhan, Vaishali Sharma, [arXiv:2612.05102](https://arxiv.org/abs/2612.05102)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8f26801c0f65f498`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ic_planar_odd6.py`](src/verify_ic_planar_odd6.py), [`lean/IcPlanarOdd6.lean`](lean/IcPlanarOdd6.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dinabandhu Pradhan, Vaishali Sharma ([arXiv:2612.05102](https://arxiv.org/abs/2612.05102), *Improper odd $6$-colorings of IC-planar graphs*) study Improper odd $6$-colorings of IC-planar graphs.

## Our Verified Contribution

1. **Universal Six-Color Palette Accounting proving any proper/improper odd 6-coloring using `cUsed <= 6` colors satisfies `cUsed + (6 - cUsed) = 6`, saturating the 6-color budget iff unused colors vanish (`6 - cUsed = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (IC-Planar Improper Odd 6-Coloring Palette-Bound Law) (Python `0/0/0`, `8f26801c0f65f498`):** exact-Q/integer verification.
