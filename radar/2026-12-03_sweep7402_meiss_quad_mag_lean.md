# Sweep #7402 — Quadrupole-induced alignment and sensing with Meissner-levitated micromagnets: Constructive Lean 4 Universal Levitation Stiffness Split proving total Meissner-image torsional stiffness `kTot` decomposed into image-dipole term `kDip` and higher-order quadrupole-alignment term `1 <= kQuad` (`kDip + kQuad = kTot`) satisfies `kDip < kTot` and `kTot - kDip = kQuad`. (`arXiv:2611.35125`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Zhiyuan Wei, Vanessa Wachter, Yiqi Wang et al. ([arXiv:2611.35125](https://arxiv.org/abs/2611.35125))
- **Contribution:** `contributions/2026-12-04_meiss-quad-mag-lean` (#7140)
- **Verification:** Python `0/0/0` (`d61a1a8d815c8d0b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Levitation Stiffness Split proving total Meissner-image torsional stiffness `kTot` decomposed into image-dipole term `kDip` and higher-order quadrupole-alignment term `1 <= kQuad` (`kDip + kQuad = kTot`) satisfies `kDip < kTot` and `kTot - kDip = kQuad`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Meissner-Levitated Micromagnet Dipole-vs-Quadrupole Restoring-Torque Split) (`0/0/0`):** exact arithmetic audit (`d61a1a8d815c8d0b`).
