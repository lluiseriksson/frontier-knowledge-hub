# Near-real-time, meter-scale 3D urban wind modeling for low-altitude micrometeorology: numerical verification of a GPU-accelerated lattice Boltzmann framework: Constructive Lean 4 Physical Conservation-Dissipation Budget Split

- **Original Paper:** Shuai Han, Huanxia Wei, Yue Cao et al., [arXiv:2607.04516](https://arxiv.org/abs/2607.04516)
- **Date (UTC):** 2026-12-13T06:12:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d457b6c269e12df9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_real_time_meter_scale_04516.py`](src/verify_real_time_meter_scale_04516.py), [`lean/RealTimeMeterScale04516.lean`](lean/RealTimeMeterScale04516.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shuai Han, Huanxia Wei, Yue Cao et al. ([arXiv:2607.04516](https://arxiv.org/abs/2607.04516), *Near-real-time, meter-scale 3D urban wind modeling for low-altitude micrometeorology: numerical verification of a GPU-accelerated lattice Boltzmann framework*) present results in physics.flu-dyn.

## Our Verified Contribution

1. **Universal Physical Conservation-Dissipation Budget Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `d457b6c269e12df9`):** exact rational/integer verification.
