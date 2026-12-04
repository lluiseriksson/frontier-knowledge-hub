# Sweep #4149 — ESAR: How Entropy-Based Methods can improve Hallucination Detection in LLMs: Constructive Lean 4 Universal entropy-separation margin proving whenever factual generation entropy falls strictly below threshold `tau` and hallucinated entropy strictly exceeds `tau` (`hF < tau` and `tau < hH`), the decision gap decomposes additively (`hH - hF = (hH - tau) + (tau - hF)`) (`arXiv:2612.01308`)

- **Date (UTC):** 2026-12-04T09:45:24Z
- **Original author(s):** Jasko Miebs, Falko Baustian ([arXiv:2612.01308](https://arxiv.org/abs/2612.01308))
- **Contribution:** `contributions/2026-12-04_esar-entropy-halluc-lean` (#4049)
- **Verification:** Python `0/0/0` (`7e9b8ab8f3bf7a04`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal entropy-separation margin proving whenever factual generation entropy falls strictly below threshold `tau` and hallucinated entropy strictly exceeds `tau` (`hF < tau` and `tau < hH`), the decision gap decomposes additively (`hH - hF = (hH - tau) + (tau - hF)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (ESAR Entropy-Threshold Hallucination Separation Margin) (`0/0/0`):** exact arithmetic audit (`7e9b8ab8f3bf7a04`).
