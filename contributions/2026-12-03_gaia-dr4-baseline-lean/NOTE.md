# Gaia Data Release 4: The Gaia ESA archive: Constructive Lean 4 Universal cubic mission-baseline precision monotonicity (`T1 <= T2 => T1^3 <= T2^3`) and exact DR4 (66 mo) vs DR3 (34 mo) >7x proper-motion variance-reduction theorem

- **Original Paper:** J. H. J. de Bruijne, S. Massalkhi, H. Cánovas, P. García-Lario, J. Bakker, E. Utrilla Molina, [arXiv:2612.02808](https://arxiv.org/abs/2612.02808)
- **Date (UTC):** 2026-12-04T02:34:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2383fde175ee2af5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_dr4_baseline.py`](src/verify_gaia_dr4_baseline.py), [`lean/GaiaDr4Baseline.lean`](lean/GaiaDr4Baseline.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

J. H. J. de Bruijne, S. Massalkhi, H. Cánovas, P. García-Lario, J. Bakker, E. Utrilla Molina ([arXiv:2612.02808](https://arxiv.org/abs/2612.02808), *Gaia Data Release 4: The Gaia ESA archive*) study Gaia Data Release 4: The Gaia ESA archive.

## Our Verified Contribution

1. **Universal cubic mission-baseline precision monotonicity (`T1 <= T2 => T1^3 <= T2^3`) and exact DR4 (66 mo) vs DR3 (34 mo) >7x proper-motion variance-reduction theorem (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 Cubic Proper-Motion Variance Reduction Scaling) (Python `0/0/0`, `2383fde175ee2af5`):** exact-Q/integer verification.
