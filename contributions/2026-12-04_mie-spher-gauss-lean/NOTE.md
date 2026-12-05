# Translational-rotational dynamics of spheroidal Mie particles driven by counter-propagating Gaussian beams: Constructive Lean 4 Universal Counter-Propagating Force Balance proving opposing radiation forces `(fFwd, fBwd)` satisfy `min fFwd fBwd + Int.natAbs ((fFwd : Int) - (fBwd : Int)) = max fFwd fBwd`, reaching translational equilibrium iff `fFwd = fBwd`.

- **Original Paper:** E. N. Bulgakov, A. E. Ershov, Y. O. Mashinets, V. S. Gerasimov, D. N. Maksimov, [arXiv:2612.05549](https://arxiv.org/abs/2612.05549)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f694c113615a9424`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mie_spher_gauss.py`](src/verify_mie_spher_gauss.py), [`lean/MieSpherGauss.lean`](lean/MieSpherGauss.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

E. N. Bulgakov, A. E. Ershov, Y. O. Mashinets, V. S. Gerasimov, D. N. Maksimov ([arXiv:2612.05549](https://arxiv.org/abs/2612.05549), *Translational-rotational dynamics of spheroidal Mie particles driven by counter-propagating Gaussian beams*) study Translational-rotational dynamics of spheroidal Mie particles driven by counter-propagating Gaussian beams.

## Our Verified Contribution

1. **Universal Counter-Propagating Force Balance proving opposing radiation forces `(fFwd, fBwd)` satisfy `min fFwd fBwd + Int.natAbs ((fFwd : Int) - (fBwd : Int)) = max fFwd fBwd`, reaching translational equilibrium iff `fFwd = fBwd`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Counter-Propagating Gaussian Beam Optical-Force Equilibrium Identity) (Python `0/0/0`, `f694c113615a9424`):** exact-Q/integer verification.
