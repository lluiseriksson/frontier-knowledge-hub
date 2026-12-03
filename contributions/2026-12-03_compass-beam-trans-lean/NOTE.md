# COMPASS: Physics-aware adaptive autonomy for particle accelerator commissioning: Constructive Lean 4 Universal two-stage beamline transmission theorem (`T1 = n1 / D`, `T2 = n2 / D`, `0 < n1, n2 < D`)

- **Original Paper:** Junsheng Wang, Zhijun Wang, Xiaolong Chen, Penghui Shao, Xunye Cai, Yuchen Wang, [arXiv:2612.01675](https://arxiv.org/abs/2612.01675)
- **Date (UTC):** 2026-12-03T22:41:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`245f88986e719c0d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_compass_beam_trans.py`](src/verify_compass_beam_trans.py), [`lean/CompassBeamTrans.lean`](lean/CompassBeamTrans.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junsheng Wang, Zhijun Wang, Xiaolong Chen, Penghui Shao, Xunye Cai, Yuchen Wang ([arXiv:2612.01675](https://arxiv.org/abs/2612.01675), *COMPASS: Physics-aware adaptive autonomy for particle accelerator commissioning*) study COMPASS: Physics-aware adaptive autonomy for particle accelerator commissioning.

## Our Verified Contribution

1. **Universal two-stage beamline transmission theorem (`T1 = n1 / D`, `T2 = n2 / D`, `0 < n1, n2 < D`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`COMPASS` Particle Accelerator Commissioning: Two-Stage Beam Transmission Bound) (Python `0/0/0`, `245f88986e719c0d`):** exact-Q/integer verification.
