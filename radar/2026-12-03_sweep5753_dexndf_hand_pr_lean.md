# Sweep #5753 — DexNDF: Object-Aware Geometric Dexterous Hand Priors: Constructive Lean 4 Universal Signed-Distance Non-Penetration Safety proving any finger-surface clearance `0 <= dSdf` in `Int` shifted outward by positive grasp margin `1 <= m` strictly avoids object penetration `0 < dSdf + m` and `dSdf < dSdf + m` (`arXiv:2612.06306`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Zuhao Liu, Tolga Birdal ([arXiv:2612.06306](https://arxiv.org/abs/2612.06306))
- **Contribution:** `contributions/2026-12-04_dexndf-hand-pr-lean` (#5577)
- **Verification:** Python `0/0/0` (`b3e2f579f1b9a284`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Signed-Distance Non-Penetration Safety proving any finger-surface clearance `0 <= dSdf` in `Int` shifted outward by positive grasp margin `1 <= m` strictly avoids object penetration `0 < dSdf + m` and `dSdf < dSdf + m` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (DexNDF Object-Aware Dexterous-Hand Non-Penetration Clearance Bound) (`0/0/0`):** exact arithmetic audit (`b3e2f579f1b9a284`).
