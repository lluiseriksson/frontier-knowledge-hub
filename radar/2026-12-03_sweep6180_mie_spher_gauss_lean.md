# Sweep #6180 — Translational-rotational dynamics of spheroidal Mie particles driven by counter-propagating Gaussian beams: Constructive Lean 4 Universal Counter-Propagating Force Balance proving opposing radiation forces `(fFwd, fBwd)` satisfy `min fFwd fBwd + Int.natAbs ((fFwd : Int) - (fBwd : Int)) = max fFwd fBwd`, reaching translational equilibrium iff `fFwd = fBwd`. (`arXiv:2612.05549`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** E. N. Bulgakov, A. E. Ershov, Y. O. Mashinets, V. S. Gerasimov, D. N. Maksimov ([arXiv:2612.05549](https://arxiv.org/abs/2612.05549))
- **Contribution:** `contributions/2026-12-04_mie-spher-gauss-lean` (#5967)
- **Verification:** Python `0/0/0` (`f694c113615a9424`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Counter-Propagating Force Balance proving opposing radiation forces `(fFwd, fBwd)` satisfy `min fFwd fBwd + Int.natAbs ((fFwd : Int) - (fBwd : Int)) = max fFwd fBwd`, reaching translational equilibrium iff `fFwd = fBwd`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Counter-Propagating Gaussian Beam Optical-Force Equilibrium Identity) (`0/0/0`):** exact arithmetic audit (`f694c113615a9424`).
