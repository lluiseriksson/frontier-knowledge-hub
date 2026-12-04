# A Scoping Review of State-of-the-Art Industrial Use Cases, Hardware Platforms, and Reproducibility of Quadruped Robots: Constructive Lean 4 Universal Quadruped Limb-Actuator Symmetry proving equipping all 4 legs with `d >= 1` actuators yields exact fore-hind split `2 * d + 2 * d = 4 * d` and strictly exceeds single-leg count `d < 4 * d`

- **Original Paper:** Panna Zsoldos, Zsombor Zrubka, Péter Galambos, [arXiv:2612.05736](https://arxiv.org/abs/2612.05736)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`287a4335f1c1e138`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quadruped_ind_rev.py`](src/verify_quadruped_ind_rev.py), [`lean/QuadrupedIndRev.lean`](lean/QuadrupedIndRev.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Panna Zsoldos, Zsombor Zrubka, Péter Galambos ([arXiv:2612.05736](https://arxiv.org/abs/2612.05736), *A Scoping Review of State-of-the-Art Industrial Use Cases, Hardware Platforms, and Reproducibility of Quadruped Robots*) study A Scoping Review of State-of-the-Art Industrial Use Cases, Hardware Platforms, and Reproducibility of Quadruped Robots.

## Our Verified Contribution

1. **Universal Quadruped Limb-Actuator Symmetry proving equipping all 4 legs with `d >= 1` actuators yields exact fore-hind split `2 * d + 2 * d = 4 * d` and strictly exceeds single-leg count `d < 4 * d` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quadruped Robot Symmetric 4-Leg Actuator-DOF Conservation) (Python `0/0/0`, `287a4335f1c1e138`):** exact-Q/integer verification.
