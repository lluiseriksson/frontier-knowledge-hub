# SOLE Searching: Simulated Foot Drops for Perceptive Humanoid Locomotion: Constructive Lean 4 Universal foot-drop elevation law proving experiencing a positive step-down drop `1 <= d <= z0` strictly lowers humanoid stance height while conserving vertical displacement (`z0 - d < z0` and `(z0 - d) + d = z0`)

- **Original Paper:** Shivam Sood, Viswesh Nagaswamy Rajesh, Somnath Sendhil Kumar, Sangkyung Kwak, Jeric Lew, Srujan Deolasee, [arXiv:2612.01397](https://arxiv.org/abs/2612.01397)
- **Date (UTC):** 2026-12-04T09:45:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f938e3395c41ae9c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sole_footdrop_step.py`](src/verify_sole_footdrop_step.py), [`lean/SoleFootdropStep.lean`](lean/SoleFootdropStep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shivam Sood, Viswesh Nagaswamy Rajesh, Somnath Sendhil Kumar, Sangkyung Kwak, Jeric Lew, Srujan Deolasee ([arXiv:2612.01397](https://arxiv.org/abs/2612.01397), *SOLE Searching: Simulated Foot Drops for Perceptive Humanoid Locomotion*) study SOLE Searching: Simulated Foot Drops for Perceptive Humanoid Locomotion.

## Our Verified Contribution

1. **Universal foot-drop elevation law proving experiencing a positive step-down drop `1 <= d <= z0` strictly lowers humanoid stance height while conserving vertical displacement (`z0 - d < z0` and `(z0 - d) + d = z0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SOLE Simulated Foot-Drop Elevation Conservation) (Python `0/0/0`, `f938e3395c41ae9c`):** exact-Q/integer verification.
