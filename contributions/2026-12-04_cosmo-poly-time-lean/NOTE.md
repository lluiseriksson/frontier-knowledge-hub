# Cosmological Polytopes and the Emergence of Time(s): Constructive Lean 4 Universal Polytope-Facet Census proving total bounding facets `fTot` of a cosmological polytope partitioned into global/scattering facets `1 <= fScat` and subgraph partial-energy time-ordering facets `fSub` (`fScat + fSub = fTot`) satisfies `fSub < fTot` and `fTot - fScat = fSub`.

- **Original Paper:** Nima Arkani-Hamed, Carolina Figueiredo, Ross Glew et al., [arXiv:2611.41424](https://arxiv.org/abs/2611.41424)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f2c7543da70a99a5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cosmo_poly_time.py`](src/verify_cosmo_poly_time.py), [`lean/CosmoPolyTime.lean`](lean/CosmoPolyTime.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nima Arkani-Hamed, Carolina Figueiredo, Ross Glew et al. ([arXiv:2611.41424](https://arxiv.org/abs/2611.41424), *Cosmological Polytopes and the Emergence of Time(s)*) study Cosmological Polytopes and the Emergence of Time(s).

## Our Verified Contribution

1. **Universal Polytope-Facet Census proving total bounding facets `fTot` of a cosmological polytope partitioned into global/scattering facets `1 <= fScat` and subgraph partial-energy time-ordering facets `fSub` (`fScat + fSub = fTot`) satisfies `fSub < fTot` and `fTot - fScat = fSub`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cosmological-Polytope Total-Energy vs Partial-Energy Scattering-Facet Partition) (Python `0/0/0`, `f2c7543da70a99a5`):** exact-Q/integer verification.
