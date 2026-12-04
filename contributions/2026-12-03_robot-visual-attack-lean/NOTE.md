# Robot Control Does Not Make Agents More Robust to Visual Attacks: Constructive Lean 4 Universal embodied attack-surface monotonicity proving adding disjoint scene-embedded visual-attack successes `v` to digital prompt-injection successes `d` never decreases total compromises (`d <= d + v`), with strict increase whenever `v >= 1`

- **Original Paper:** Caibo Fu (Beihang University), Xiaoyu Zhang (The Hong Kong University of Science and Technology), Tianlin Li (Beihang University), [arXiv:2612.03452](https://arxiv.org/abs/2612.03452)
- **Date (UTC):** 2026-12-04T02:34:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`22d32d2f85de2242`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_robot_visual_attack.py`](src/verify_robot_visual_attack.py), [`lean/RobotVisualAttack.lean`](lean/RobotVisualAttack.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Caibo Fu (Beihang University), Xiaoyu Zhang (The Hong Kong University of Science and Technology), Tianlin Li (Beihang University) ([arXiv:2612.03452](https://arxiv.org/abs/2612.03452), *Robot Control Does Not Make Agents More Robust to Visual Attacks*) study Robot Control Does Not Make Agents More Robust to Visual Attacks.

## Our Verified Contribution

1. **Universal embodied attack-surface monotonicity proving adding disjoint scene-embedded visual-attack successes `v` to digital prompt-injection successes `d` never decreases total compromises (`d <= d + v`), with strict increase whenever `v >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Embodied Robot VLM Visual-Prompt Attack Surface Monotonicity) (Python `0/0/0`, `22d32d2f85de2242`):** exact-Q/integer verification.
