# SpeedWAM: Motion-Aware Adaptive Speed Control for Robot Manipulation: Constructive Lean 4 Universal adaptive-execution speedup proving shorter per-task adaptive cycle time (`tAdapt < tFixed`) strictly lowers cumulative execution duration across `1 <= K` manipulation episodes (`K * tAdapt < K * tFixed`)

- **Original Paper:** Zihan Guan, Chaojun Ni, Zhekai Wang, Xinyu Zhou, Xiaofeng Wang, Zhenliang He, [arXiv:2612.02078](https://arxiv.org/abs/2612.02078)
- **Date (UTC):** 2026-12-04T09:44:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ead6b6d383c10c2d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_speedwam_adapt.py`](src/verify_speedwam_adapt.py), [`lean/SpeedwamAdapt.lean`](lean/SpeedwamAdapt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zihan Guan, Chaojun Ni, Zhekai Wang, Xinyu Zhou, Xiaofeng Wang, Zhenliang He ([arXiv:2612.02078](https://arxiv.org/abs/2612.02078), *SpeedWAM: Motion-Aware Adaptive Speed Control for Robot Manipulation*) study SpeedWAM: Motion-Aware Adaptive Speed Control for Robot Manipulation.

## Our Verified Contribution

1. **Universal adaptive-execution speedup proving shorter per-task adaptive cycle time (`tAdapt < tFixed`) strictly lowers cumulative execution duration across `1 <= K` manipulation episodes (`K * tAdapt < K * tFixed`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SpeedWAM Adaptive Motion-Speed Manipulation Cycle-Time Dominance) (Python `0/0/0`, `ead6b6d383c10c2d`):** exact-Q/integer verification.
