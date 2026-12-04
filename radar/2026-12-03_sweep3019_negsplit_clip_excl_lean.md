# Sweep #3019 — NegSplit: Learning to Match and Exclude for Negation-Aware Image-Text Matching: Constructive Lean 4 Universal negation-exclusion equivalence proving subtracting excluded-object similarity `s_ex` strictly penalizes an image (`s_pos - s_ex < s_pos`) IFF the forbidden object has positive presence (`0 < s_ex`) (`arXiv:2612.03892`)

- **Date (UTC):** 2026-12-04T04:50:47Z
- **Original author(s):** Kacper Bujak, Kamil Pi\k{e}tak, Dominik \.Zurek, Kamil Faber ([arXiv:2612.03892](https://arxiv.org/abs/2612.03892))
- **Contribution:** `contributions/2026-12-03_negsplit-clip-excl-lean` (#2928)
- **Verification:** Python `0/0/0` (`ecd2e4500638cf68`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal negation-exclusion equivalence proving subtracting excluded-object similarity `s_ex` strictly penalizes an image (`s_pos - s_ex < s_pos`) IFF the forbidden object has positive presence (`0 < s_ex`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (NegSplit Negation-Aware Image-Text Matching Exclusion-Penalty Criterion) (`0/0/0`):** exact arithmetic audit (`ecd2e4500638cf68`).
