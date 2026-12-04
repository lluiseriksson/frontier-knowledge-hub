# PGGR-Splat: Differentiable Polarization Guidance for Feed-Forward Gaussian Geometry Refinement: Constructive Lean 4 Universal physical-Stokes consistency proving whenever linear polarization energy satisfies `s1 * s1 + s2 * s2 <= s0 * s0`, unpolarized intensity slack `s0 * s0 - (s1 * s1 + s2 * s2)` conserves total squared intensity (`(s1 * s1 + s2 * s2) + (s0 * s0 - (s1 * s1 + s2 * s2)) = s0 * s0`)

- **Original Paper:** Rongjia Yu, Tong Jia, Yizhe Liu, Kunyang Wu, [arXiv:2612.01184](https://arxiv.org/abs/2612.01184)
- **Date (UTC):** 2026-12-04T09:45:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`89c746d7c6ae631a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pggr_pol_stokes.py`](src/verify_pggr_pol_stokes.py), [`lean/PggrPolStokes.lean`](lean/PggrPolStokes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rongjia Yu, Tong Jia, Yizhe Liu, Kunyang Wu ([arXiv:2612.01184](https://arxiv.org/abs/2612.01184), *PGGR-Splat: Differentiable Polarization Guidance for Feed-Forward Gaussian Geometry Refinement*) study PGGR-Splat: Differentiable Polarization Guidance for Feed-Forward Gaussian Geometry Refinement.

## Our Verified Contribution

1. **Universal physical-Stokes consistency proving whenever linear polarization energy satisfies `s1 * s1 + s2 * s2 <= s0 * s0`, unpolarized intensity slack `s0 * s0 - (s1 * s1 + s2 * s2)` conserves total squared intensity (`(s1 * s1 + s2 * s2) + (s0 * s0 - (s1 * s1 + s2 * s2)) = s0 * s0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PGGR-Splat Physical Stokes-Vector Degree-of-Polarization Margin) (Python `0/0/0`, `89c746d7c6ae631a`):** exact-Q/integer verification.
