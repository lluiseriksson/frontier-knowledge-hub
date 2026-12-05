# How gravity turns active, chemically-fueled droplets into oscillators: Constructive Lean 4 Universal Buoyancy-Oscillation Period Split proving partitioning oscillation period `cyc = rise + sink` into buoyant ascent `rise` and sedimentation descent `1 <= sink` yields `rise < cyc` and `cyc - rise = sink`.

- **Original Paper:** Advait Thatte, Judit Sastre, Job Boekhoven et al., [arXiv:2611.38754](https://arxiv.org/abs/2611.38754)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d7c76e530ac9e367`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_grav_drop_osc.py`](src/verify_grav_drop_osc.py), [`lean/GravDropOsc.lean`](lean/GravDropOsc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Advait Thatte, Judit Sastre, Job Boekhoven et al. ([arXiv:2611.38754](https://arxiv.org/abs/2611.38754), *How gravity turns active, chemically-fueled droplets into oscillators*) study How gravity turns active, chemically-fueled droplets into oscillators.

## Our Verified Contribution

1. **Universal Buoyancy-Oscillation Period Split proving partitioning oscillation period `cyc = rise + sink` into buoyant ascent `rise` and sedimentation descent `1 <= sink` yields `rise < cyc` and `cyc - rise = sink`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gravity-Driven Chemically-Fueled Droplet-Oscillator Cycle Conservation) (Python `0/0/0`, `d7c76e530ac9e367`):** exact-Q/integer verification.
