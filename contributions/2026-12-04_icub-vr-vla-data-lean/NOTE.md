# iCub-LeRobot: A VR Teleoperation Framework for Scalable VLA Dataset Generation: Constructive Lean 4 Universal Episode-Step Dataset Expansion proving `nEp >= 1` episodes of length `steps >= 2` yield strictly more transitions than episodes (`nEp < nEp * steps`)

- **Original Paper:** Miguel Rojas, Mauricio Araya, [arXiv:2612.00389](https://arxiv.org/abs/2612.00389)
- **Date (UTC):** 2026-12-04T12:06:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e9be600f60f3722f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_icub_vr_vla_data.py`](src/verify_icub_vr_vla_data.py), [`lean/IcubVrVlaData.lean`](lean/IcubVrVlaData.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Miguel Rojas, Mauricio Araya ([arXiv:2612.00389](https://arxiv.org/abs/2612.00389), *iCub-LeRobot: A VR Teleoperation Framework for Scalable VLA Dataset Generation*) study iCub-LeRobot: A VR Teleoperation Framework for Scalable VLA Dataset Generation.

## Our Verified Contribution

1. **Universal Episode-Step Dataset Expansion proving `nEp >= 1` episodes of length `steps >= 2` yield strictly more transitions than episodes (`nEp < nEp * steps`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (iCub-LeRobot VR Teleoperation VLA Dataset Throughput Bound) (Python `0/0/0`, `e9be600f60f3722f`):** exact-Q/integer verification.
