# Sweep #4017 — CP-MOPD: Consensus Policy-Guided Multimodal Multi-Expert On-Policy Distillation: Constructive Lean 4 Universal multi-expert consensus floor proving any weighted combination of two teacher experts each achieving at least score `m` (`m <= s1`, `m <= s2`) guarantees consensus score at least `(w1 + w2) * m` (`(w1 + w2) * m <= w1 * s1 + w2 * s2`) (`arXiv:2612.01698`)

- **Date (UTC):** 2026-12-04T09:44:56Z
- **Original author(s):** Qinxuan Wang, Shuo Tang, Zheyu Zhang, Yijing Yang, Han Shu, Chuang Wang ([arXiv:2612.01698](https://arxiv.org/abs/2612.01698))
- **Contribution:** `contributions/2026-12-04_cpmopd-expert-cons-lean` (#3917)
- **Verification:** Python `0/0/0` (`a787bd6bc5c72cfb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal multi-expert consensus floor proving any weighted combination of two teacher experts each achieving at least score `m` (`m <= s1`, `m <= s2`) guarantees consensus score at least `(w1 + w2) * m` (`(w1 + w2) * m <= w1 * s1 + w2 * s2`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CP-MOPD Consensus Multi-Expert On-Policy Distillation Lower Bound) (`0/0/0`):** exact arithmetic audit (`a787bd6bc5c72cfb`).
