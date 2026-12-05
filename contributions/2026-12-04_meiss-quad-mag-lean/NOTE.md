# Quadrupole-induced alignment and sensing with Meissner-levitated micromagnets: Constructive Lean 4 Universal Levitation Stiffness Split proving total Meissner-image torsional stiffness `kTot` decomposed into image-dipole term `kDip` and higher-order quadrupole-alignment term `1 <= kQuad` (`kDip + kQuad = kTot`) satisfies `kDip < kTot` and `kTot - kDip = kQuad`.

- **Original Paper:** Zhiyuan Wei, Vanessa Wachter, Yiqi Wang et al., [arXiv:2611.35125](https://arxiv.org/abs/2611.35125)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d61a1a8d815c8d0b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_meiss_quad_mag.py`](src/verify_meiss_quad_mag.py), [`lean/MeissQuadMag.lean`](lean/MeissQuadMag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhiyuan Wei, Vanessa Wachter, Yiqi Wang et al. ([arXiv:2611.35125](https://arxiv.org/abs/2611.35125), *Quadrupole-induced alignment and sensing with Meissner-levitated micromagnets*) study Quadrupole-induced alignment and sensing with Meissner-levitated micromagnets.

## Our Verified Contribution

1. **Universal Levitation Stiffness Split proving total Meissner-image torsional stiffness `kTot` decomposed into image-dipole term `kDip` and higher-order quadrupole-alignment term `1 <= kQuad` (`kDip + kQuad = kTot`) satisfies `kDip < kTot` and `kTot - kDip = kQuad`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Meissner-Levitated Micromagnet Dipole-vs-Quadrupole Restoring-Torque Split) (Python `0/0/0`, `d61a1a8d815c8d0b`):** exact-Q/integer verification.
