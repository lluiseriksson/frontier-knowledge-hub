# CalliCanvas: Geometry-Constrained Full-Page Chinese Calligraphy Generation from Visual References: Constructive Lean 4 Universal vertical-scroll layout scaling proving adding one calligraphy column of `1 <= R` characters adds exact `R` character slots (`R * (C + 1) = R * C + R` and `R * C < R * (C + 1)`)

- **Original Paper:** Junming Chen, Yuxuan Luo, Zhouhui Lian, [arXiv:2612.02117](https://arxiv.org/abs/2612.02117)
- **Date (UTC):** 2026-12-04T09:44:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`230a0d75aacf7e4e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_callicanvas_geom.py`](src/verify_callicanvas_geom.py), [`lean/CallicanvasGeom.lean`](lean/CallicanvasGeom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junming Chen, Yuxuan Luo, Zhouhui Lian ([arXiv:2612.02117](https://arxiv.org/abs/2612.02117), *CalliCanvas: Geometry-Constrained Full-Page Chinese Calligraphy Generation from Visual References*) study CalliCanvas: Geometry-Constrained Full-Page Chinese Calligraphy Generation from Visual References.

## Our Verified Contribution

1. **Universal vertical-scroll layout scaling proving adding one calligraphy column of `1 <= R` characters adds exact `R` character slots (`R * (C + 1) = R * C + R` and `R * C < R * (C + 1)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CalliCanvas Full-Page Chinese-Calligraphy Column-Grid Capacity Law) (Python `0/0/0`, `230a0d75aacf7e4e`):** exact-Q/integer verification.
