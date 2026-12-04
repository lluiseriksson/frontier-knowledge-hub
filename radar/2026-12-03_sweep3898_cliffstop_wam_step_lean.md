# Sweep #3898 — CliffStop: How many steps do WAMs need?: Constructive Lean 4 Universal adaptive-horizon efficiency bound proving stopping at optimal cliff step (`sStop < sMax`) strictly reduces total rollout steps across `1 <= B` episodes (`B * sStop < B * sMax`) (`arXiv:2612.02072`)

- **Date (UTC):** 2026-12-04T09:44:29Z
- **Original author(s):** Hepeng Fan, Xifeng Xue, Yue Ma, Guolei Sun, Haotong Qin, Konrad Schindler ([arXiv:2612.02072](https://arxiv.org/abs/2612.02072))
- **Contribution:** `contributions/2026-12-04_cliffstop-wam-step-lean` (#3798)
- **Verification:** Python `0/0/0` (`7f62951d8d3922cc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal adaptive-horizon efficiency bound proving stopping at optimal cliff step (`sStop < sMax`) strictly reduces total rollout steps across `1 <= B` episodes (`B * sStop < B * sMax`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CliffStop World-Action-Model Early-Stopping Step-Budget Dominance) (`0/0/0`):** exact arithmetic audit (`7f62951d8d3922cc`).
