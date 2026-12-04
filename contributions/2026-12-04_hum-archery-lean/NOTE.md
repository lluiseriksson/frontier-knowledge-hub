# Autonomous Archery with a Humanoid Robot: Constructive Lean 4 Universal Concentric Target-Ring Nesting proving any arrow impact within inner bullseye squared radius `d2 <= r1 * r1` where `r1 < r2` strictly lies inside the outer scoring ring `d2 < r2 * r2`

- **Original Paper:** Brooke Zita Vrbanic, MengCheng Lau, [arXiv:2612.06032](https://arxiv.org/abs/2612.06032)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`72ea82e62d1092d0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hum_archery.py`](src/verify_hum_archery.py), [`lean/HumArchery.lean`](lean/HumArchery.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Brooke Zita Vrbanic, MengCheng Lau ([arXiv:2612.06032](https://arxiv.org/abs/2612.06032), *Autonomous Archery with a Humanoid Robot*) study Autonomous Archery with a Humanoid Robot.

## Our Verified Contribution

1. **Universal Concentric Target-Ring Nesting proving any arrow impact within inner bullseye squared radius `d2 <= r1 * r1` where `r1 < r2` strictly lies inside the outer scoring ring `d2 < r2 * r2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Autonomous Humanoid Archery Concentric Target-Ring Containment Bound) (Python `0/0/0`, `72ea82e62d1092d0`):** exact-Q/integer verification.
