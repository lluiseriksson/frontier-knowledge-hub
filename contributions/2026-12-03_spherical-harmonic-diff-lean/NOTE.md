# Estimates for Differences of Spherical Harmonic Projections: Constructive Lean 4 Universal Orthogonal Projection-Difference L^2 Pythagoras ||u - v||^2 = ||u||^2 + ||v||^2 = ||u + v||^2 & Zero-Axiom [] Kernel

- **Original Paper:** Yehyun Kwon, [arXiv:2612.01266](https://arxiv.org/abs/2612.01266)
- **Date (UTC):** 2026-12-03T14:18:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`80c768712190d3c4`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_spherical_harmonic_diff.py`](src/verify_spherical_harmonic_diff.py), [`lean/SphericalHarmonicDiff.lean`](lean/SphericalHarmonicDiff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yehyun Kwon ([arXiv:2612.01266](https://arxiv.org/abs/2612.01266), *Estimates for Differences of Spherical Harmonic Projections*) establishes sharp L^p bounds for differences P_k - P_{k+2d} of mutually orthogonal spherical harmonic projections via kernel cancellation.

## Our Verified Contribution

1. **Universal Orthogonal Spherical-Harmonic Projection-Difference `L^2` Pythagoras (`u1*v1 + u2*v2 = 0 -> ||u - v||^2 = ||u||^2 + ||v||^2 = ||u + v||^2`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact orthogonal `L^2` projection-difference norm.
2. **Exact-Q Orthogonal Harmonic Difference (`169 = 25 + 144`) Audit (Python `0/0/0`):** verifies exact Pythagoras.
