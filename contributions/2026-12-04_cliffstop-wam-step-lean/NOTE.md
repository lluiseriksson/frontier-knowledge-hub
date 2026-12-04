# CliffStop: How many steps do WAMs need?: Constructive Lean 4 Universal adaptive-horizon efficiency bound proving stopping at optimal cliff step (`sStop < sMax`) strictly reduces total rollout steps across `1 <= B` episodes (`B * sStop < B * sMax`)

- **Original Paper:** Hepeng Fan, Xifeng Xue, Yue Ma, Guolei Sun, Haotong Qin, Konrad Schindler, [arXiv:2612.02072](https://arxiv.org/abs/2612.02072)
- **Date (UTC):** 2026-12-04T09:44:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7f62951d8d3922cc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cliffstop_wam_step.py`](src/verify_cliffstop_wam_step.py), [`lean/CliffstopWamStep.lean`](lean/CliffstopWamStep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hepeng Fan, Xifeng Xue, Yue Ma, Guolei Sun, Haotong Qin, Konrad Schindler ([arXiv:2612.02072](https://arxiv.org/abs/2612.02072), *CliffStop: How many steps do WAMs need?*) study CliffStop: How many steps do WAMs need?.

## Our Verified Contribution

1. **Universal adaptive-horizon efficiency bound proving stopping at optimal cliff step (`sStop < sMax`) strictly reduces total rollout steps across `1 <= B` episodes (`B * sStop < B * sMax`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CliffStop World-Action-Model Early-Stopping Step-Budget Dominance) (Python `0/0/0`, `7f62951d8d3922cc`):** exact-Q/integer verification.
