# Z-Twin: From Anatomy Atlas to Physics Simulation of the Human Body - Contracting Soft-Tissue Muscles Produce Functional Movement: Constructive Lean 4 Universal Co-Contraction Torque Invariance proving adding equal isometric co-contraction `c : Int` to both agonist (`tAg`) and antagonist (`tAnt`) muscles leaves net joint torque invariant `(tAg + c) - (tAnt + c) = tAg - tAnt` while lifting joint stiffness `(tAg + c) + (tAnt + c) = (tAg + tAnt) + 2 * c`

- **Original Paper:** Tim Unger, R. James Cotton, [arXiv:2612.05768](https://arxiv.org/abs/2612.05768)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2d444abf986262a2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ztwin_muscle.py`](src/verify_ztwin_muscle.py), [`lean/ZtwinMuscle.lean`](lean/ZtwinMuscle.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tim Unger, R. James Cotton ([arXiv:2612.05768](https://arxiv.org/abs/2612.05768), *Z-Twin: From Anatomy Atlas to Physics Simulation of the Human Body - Contracting Soft-Tissue Muscles Produce Functional Movement*) study Z-Twin: From Anatomy Atlas to Physics Simulation of the Human Body - Contracting Soft-Tissue Muscles Produce Functional Movement.

## Our Verified Contribution

1. **Universal Co-Contraction Torque Invariance proving adding equal isometric co-contraction `c : Int` to both agonist (`tAg`) and antagonist (`tAnt`) muscles leaves net joint torque invariant `(tAg + c) - (tAnt + c) = tAg - tAnt` while lifting joint stiffness `(tAg + c) + (tAnt + c) = (tAg + tAnt) + 2 * c` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Z-Twin Agonist-Antagonist Muscle Joint-Torque Balance Law) (Python `0/0/0`, `2d444abf986262a2`):** exact-Q/integer verification.
