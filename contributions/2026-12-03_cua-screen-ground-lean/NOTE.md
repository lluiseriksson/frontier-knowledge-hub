# Grounded Policy Learning for Computer Use Agents: Constructive Lean 4 Universal grounded-support contraction proving restricting policy actions to visible screen elements (`aVis`) strictly shrinks candidate action cardinality below ungrounded support (`aVis + aUnvis`) whenever `0 < aUnvis`

- **Original Paper:** Hyunseo Yang, Byungwoo Jeon, Jinheon Baek, Jinwoo Shin, [arXiv:2612.04357](https://arxiv.org/abs/2612.04357)
- **Date (UTC):** 2026-12-04T02:34:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8372f6100c489e76`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cua_screen_ground.py`](src/verify_cua_screen_ground.py), [`lean/CuaScreenGround.lean`](lean/CuaScreenGround.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hyunseo Yang, Byungwoo Jeon, Jinheon Baek, Jinwoo Shin ([arXiv:2612.04357](https://arxiv.org/abs/2612.04357), *Grounded Policy Learning for Computer Use Agents*) study Grounded Policy Learning for Computer Use Agents.

## Our Verified Contribution

1. **Universal grounded-support contraction proving restricting policy actions to visible screen elements (`aVis`) strictly shrinks candidate action cardinality below ungrounded support (`aVis + aUnvis`) whenever `0 < aUnvis` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Grounded Computer-Use Agent Action-Space Pruning Dominance) (Python `0/0/0`, `8372f6100c489e76`):** exact-Q/integer verification.
