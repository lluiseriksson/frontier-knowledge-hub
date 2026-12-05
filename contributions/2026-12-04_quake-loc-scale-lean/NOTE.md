# Earthquake magnitude dependence: Scale invariance through local broken scaling: Constructive Lean 4 Universal Broken-Scaling Threshold Ordering proving for positive local cutoff `1 <= mMin` and positive magnitude increment `1 <= dm`, the upper magnitude `mMin + dm` strictly exceeds both `mMin < mMin + dm` and `dm < mMin + dm` with `(mMin + dm) - mMin = dm`.

- **Original Paper:** Didier Sornette, Giuseppe Petrillo, [arXiv:2611.41350](https://arxiv.org/abs/2611.41350)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dc2dc37ccfc1e93c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quake_loc_scale.py`](src/verify_quake_loc_scale.py), [`lean/QuakeLocScale.lean`](lean/QuakeLocScale.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Didier Sornette, Giuseppe Petrillo ([arXiv:2611.41350](https://arxiv.org/abs/2611.41350), *Earthquake magnitude dependence: Scale invariance through local broken scaling*) study Earthquake magnitude dependence: Scale invariance through local broken scaling.

## Our Verified Contribution

1. **Universal Broken-Scaling Threshold Ordering proving for positive local cutoff `1 <= mMin` and positive magnitude increment `1 <= dm`, the upper magnitude `mMin + dm` strictly exceeds both `mMin < mMin + dm` and `dm < mMin + dm` with `(mMin + dm) - mMin = dm`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Earthquake Local-Broken-Scaling Magnitude-Gap Identity) (Python `0/0/0`, `dc2dc37ccfc1e93c`):** exact-Q/integer verification.
