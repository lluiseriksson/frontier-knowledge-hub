# VishingArena: Evaluating Role-Dependent Safety of AI Agents under Social-Engineering Attacks: Constructive Lean 4 Universal role-dependent safety bound proving worst-case vulnerability `max v1 v2` across two delegated authority roles dominates both single-role estimates (`v1 <= max v1 v2 ∧ v2 <= max v1 v2`) and vanishes IFF both roles are safe

- **Original Paper:** Jeongmin Lee, Seung Yun, Jinxia Huang, [arXiv:2612.01196](https://arxiv.org/abs/2612.01196)
- **Date (UTC):** 2026-12-04T04:50:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a12374a233e3f361`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vishing_role_safe.py`](src/verify_vishing_role_safe.py), [`lean/VishingRoleSafe.lean`](lean/VishingRoleSafe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jeongmin Lee, Seung Yun, Jinxia Huang ([arXiv:2612.01196](https://arxiv.org/abs/2612.01196), *VishingArena: Evaluating Role-Dependent Safety of AI Agents under Social-Engineering Attacks*) study VishingArena: Evaluating Role-Dependent Safety of AI Agents under Social-Engineering Attacks.

## Our Verified Contribution

1. **Universal role-dependent safety bound proving worst-case vulnerability `max v1 v2` across two delegated authority roles dominates both single-role estimates (`v1 <= max v1 v2 ∧ v2 <= max v1 v2`) and vanishes IFF both roles are safe (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VishingArena Role-Dependent Worst-Case Agent Safety Bound) (Python `0/0/0`, `a12374a233e3f361`):** exact-Q/integer verification.
