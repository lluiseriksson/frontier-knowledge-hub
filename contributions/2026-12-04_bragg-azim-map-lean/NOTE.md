# Automated crystal orientation mapping by analytic azimuthal-harmonic correlation of sparse Bragg peak lists: Constructive Lean 4 Universal Sparse-Harmonic Cost Bound proving evaluating `1 <= mHarm` azimuthal Fourier harmonics over `1 <= nPeaks` sparse Bragg reflections requires exact product `nPeaks * mHarm` terms dominating both factors (`nPeaks <= nPeaks * mHarm ∧ mHarm <= nPeaks * mHarm`).

- **Original Paper:** Shengbo You, Jonas Metz, Johannes Boehmer, Mingjian Wu, Johannes Will, Jan Vollhüter, Steffen Neumeier, Pei-Chun Liao, Julien Bachmann, Erdmann Spiecker, Philipp M. Pelz, [arXiv:2612.06060](https://arxiv.org/abs/2612.06060)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f40b942190048506`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bragg_azim_map.py`](src/verify_bragg_azim_map.py), [`lean/BraggAzimMap.lean`](lean/BraggAzimMap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shengbo You, Jonas Metz, Johannes Boehmer, Mingjian Wu, Johannes Will, Jan Vollhüter, Steffen Neumeier, Pei-Chun Liao, Julien Bachmann, Erdmann Spiecker, Philipp M. Pelz ([arXiv:2612.06060](https://arxiv.org/abs/2612.06060), *Automated crystal orientation mapping by analytic azimuthal-harmonic correlation of sparse Bragg peak lists*) study Automated crystal orientation mapping by analytic azimuthal-harmonic correlation of sparse Bragg peak lists.

## Our Verified Contribution

1. **Universal Sparse-Harmonic Cost Bound proving evaluating `1 <= mHarm` azimuthal Fourier harmonics over `1 <= nPeaks` sparse Bragg reflections requires exact product `nPeaks * mHarm` terms dominating both factors (`nPeaks <= nPeaks * mHarm ∧ mHarm <= nPeaks * mHarm`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sparse Bragg-Peak Azimuthal-Harmonic Correlation Work Bound) (Python `0/0/0`, `f40b942190048506`):** exact-Q/integer verification.
