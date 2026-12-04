# ReGeoVLN: Reliability-Guided Geometric State Learning for Vision-Language Navigation: Constructive Lean 4 Universal reliability-weighted enclosure proving mixing an unreliable geometric estimate `sLo` with a reliable estimate `sHi` (`sLo <= sHi`) under weights `(w1, w2)` stays enclosed in `[(w1 + w2) * sLo, (w1 + w2) * sHi]`

- **Original Paper:** Ruiqi Zeng, Han Zhou, Lucy Jiao, Zhejia Wen, Jianya Guo, Tengteng Pan, [arXiv:2612.01147](https://arxiv.org/abs/2612.01147)
- **Date (UTC):** 2026-12-04T09:45:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2903f96d983f2309`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_regeovln_geom_rel.py`](src/verify_regeovln_geom_rel.py), [`lean/RegeovlnGeomRel.lean`](lean/RegeovlnGeomRel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruiqi Zeng, Han Zhou, Lucy Jiao, Zhejia Wen, Jianya Guo, Tengteng Pan ([arXiv:2612.01147](https://arxiv.org/abs/2612.01147), *ReGeoVLN: Reliability-Guided Geometric State Learning for Vision-Language Navigation*) study ReGeoVLN: Reliability-Guided Geometric State Learning for Vision-Language Navigation.

## Our Verified Contribution

1. **Universal reliability-weighted enclosure proving mixing an unreliable geometric estimate `sLo` with a reliable estimate `sHi` (`sLo <= sHi`) under weights `(w1, w2)` stays enclosed in `[(w1 + w2) * sLo, (w1 + w2) * sHi]` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ReGeoVLN Reliability-Guided Geometric-State Convex Enclosure) (Python `0/0/0`, `2903f96d983f2309`):** exact-Q/integer verification.
