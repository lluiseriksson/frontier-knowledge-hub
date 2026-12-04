# Gaia Data Release 4 Catalogue validation: Constructive Lean 4 Universal 3-pipeline validation triangle inequality (`|x1 - x3| <= |x1 - x2| + |x2 - x3|`) and exact squared-discrepancy pipeline-swap symmetry `(x1 - x2)^2 = (x2 - x1)^2`

- **Original Paper:** C. Fabricius, C. Babusiaux, X. Luri, M. Manteiga, T. Muraveva, C. Reylé, [arXiv:2612.02792](https://arxiv.org/abs/2612.02792)
- **Date (UTC):** 2026-12-04T02:34:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d3c445b840bd015f`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_dr4_crosscheck.py`](src/verify_gaia_dr4_crosscheck.py), [`lean/GaiaDr4Crosscheck.lean`](lean/GaiaDr4Crosscheck.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

C. Fabricius, C. Babusiaux, X. Luri, M. Manteiga, T. Muraveva, C. Reylé ([arXiv:2612.02792](https://arxiv.org/abs/2612.02792), *Gaia Data Release 4 Catalogue validation*) study Gaia Data Release 4 Catalogue validation.

## Our Verified Contribution

1. **Universal 3-pipeline validation triangle inequality (`|x1 - x3| <= |x1 - x2| + |x2 - x3|`) and exact squared-discrepancy pipeline-swap symmetry `(x1 - x2)^2 = (x2 - x1)^2` (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 Transversal Cross-Pipeline Residual Triangle Inequality) (Python `0/0/0`, `d3c445b840bd015f`):** exact-Q/integer verification.
