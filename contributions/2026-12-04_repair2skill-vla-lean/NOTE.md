# Repair2Skill: A Vision-Language-Action Framework for Robotic Furniture Repair: Constructive Lean 4 Universal Repair-Skill Subtask Conservation proving completed repair primitives `nDone` plus remaining steps `nRem` (`nDone + nRem = nTot`) satisfy `nDone <= nTot ∧ nTot - nDone = nRem`

- **Original Paper:** Mukesh Mani Tripathi, Huang Xin, Qingqing Li, [arXiv:2612.04796](https://arxiv.org/abs/2612.04796)
- **Date (UTC):** 2026-12-04T18:59:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2cbb3ce69d732dd5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_repair2skill_vla.py`](src/verify_repair2skill_vla.py), [`lean/Repair2skillVla.lean`](lean/Repair2skillVla.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mukesh Mani Tripathi, Huang Xin, Qingqing Li ([arXiv:2612.04796](https://arxiv.org/abs/2612.04796), *Repair2Skill: A Vision-Language-Action Framework for Robotic Furniture Repair*) study Repair2Skill: A Vision-Language-Action Framework for Robotic Furniture Repair.

## Our Verified Contribution

1. **Universal Repair-Skill Subtask Conservation proving completed repair primitives `nDone` plus remaining steps `nRem` (`nDone + nRem = nTot`) satisfy `nDone <= nTot ∧ nTot - nDone = nRem` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Repair2Skill Robotic Furniture-Repair Subtask Progress Conservation) (Python `0/0/0`, `2cbb3ce69d732dd5`):** exact-Q/integer verification.
