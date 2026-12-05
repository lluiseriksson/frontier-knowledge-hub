# Euclid. High signal-to-noise angular power spectrum reconstruction with limited sky coverage: Constructive Lean 4 Universal Full-Sky Footprint Partition proving partitioning the full celestial sphere `tot = obs + msk` into Euclid observed footprint `obs` and masked Galactic/ecliptic plane `1 <= msk` satisfies `obs < tot` and `tot - obs = msk`.

- **Original Paper:** Euclid Collaboration, J. Ruiz-Zapatero, N. Tessore et al., [arXiv:2611.37637](https://arxiv.org/abs/2611.37637)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d1476163e47a0535`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_euclid_pcl_rec.py`](src/verify_euclid_pcl_rec.py), [`lean/EuclidPclRec.lean`](lean/EuclidPclRec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Euclid Collaboration, J. Ruiz-Zapatero, N. Tessore et al. ([arXiv:2611.37637](https://arxiv.org/abs/2611.37637), *Euclid. High signal-to-noise angular power spectrum reconstruction with limited sky coverage*) study Euclid. High signal-to-noise angular power spectrum reconstruction with limited sky coverage.

## Our Verified Contribution

1. **Universal Full-Sky Footprint Partition proving partitioning the full celestial sphere `tot = obs + msk` into Euclid observed footprint `obs` and masked Galactic/ecliptic plane `1 <= msk` satisfies `obs < tot` and `tot - obs = msk`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Euclid Partial-Sky Angular-Power-Spectrum Footprint vs Mask Conservation) (Python `0/0/0`, `d1476163e47a0535`):** exact-Q/integer verification.
