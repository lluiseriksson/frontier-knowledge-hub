# Micro-Hz Gravitational wave Interferometric Sensor (muGIS): Constructive Lean 4 Universal Low-Frequency Quadratic Acceleration-Noise Penalty & Longer-Baseline Gain Theorem

- **Original Paper:** Reza Ebadi, Surjeet Rajendran, [arXiv:2612.02571](https://arxiv.org/abs/2612.02571)
- **Date (UTC):** 2026-12-03T21:00:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f16fe045d48083a7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mugis_microhz_gw.py`](src/verify_mugis_microhz_gw.py), [`lean/MugisMicrohzGw.lean`](lean/MugisMicrohzGw.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Reza Ebadi, Surjeet Rajendran ([arXiv:2612.02571](https://arxiv.org/abs/2612.02571), *Micro-Hz Gravitational wave Interferometric Sensor (muGIS)*) propose a hybrid atom-optical satellite interferometer targeting the micro-Hz gravitational-wave band by isolating test masses from acceleration noise.

## Our Verified Contribution

1. **Universal Low-Frequency Quadratic Acceleration-Noise Penalty & Longer-Baseline Gain Theorem (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q 1 mHz to 1 uHz (10^6x) Isolation Scaling Audit (Python `0/0/0`, `f16fe045d48083a7`):** exact-Q/integer verification.
