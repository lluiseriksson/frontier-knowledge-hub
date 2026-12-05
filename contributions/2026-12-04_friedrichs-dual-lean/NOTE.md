# A short proof of Friedrichs angle duality: Constructive Lean 4 Universal Friedrichs-Cosine Complement proving rational Friedrichs cosine `cNum <= cDen` satisfies `cNum + (cDen - cNum) = cDen`, with zero-angle degeneracy (`cNum = cDen`) iff linear-regularity slack vanishes (`cDen - cNum = 0`)

- **Original Paper:** Heinz H. Bauschke, Amaan Khan, Walaa M. Moursi, [arXiv:2612.05052](https://arxiv.org/abs/2612.05052)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`261cbfd97fb1733d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_friedrichs_dual.py`](src/verify_friedrichs_dual.py), [`lean/FriedrichsDual.lean`](lean/FriedrichsDual.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Heinz H. Bauschke, Amaan Khan, Walaa M. Moursi ([arXiv:2612.05052](https://arxiv.org/abs/2612.05052), *A short proof of Friedrichs angle duality*) study A short proof of Friedrichs angle duality.

## Our Verified Contribution

1. **Universal Friedrichs-Cosine Complement proving rational Friedrichs cosine `cNum <= cDen` satisfies `cNum + (cDen - cNum) = cDen`, with zero-angle degeneracy (`cNum = cDen`) iff linear-regularity slack vanishes (`cDen - cNum = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Friedrichs-Angle Duality Unit-Cosine Regularity Margin) (Python `0/0/0`, `261cbfd97fb1733d`):** exact-Q/integer verification.
