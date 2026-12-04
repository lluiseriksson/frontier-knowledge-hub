# Sweep #5034 — Conserving Relevance in Explaining Transformers with Layer-Wise Relevance Propagation: Constructive Lean 4 Universal Multi-Layer LRP Conservation Transitivity proving that if Layer 1->2 conserves signed relevance `a1 + a2 + a3 = b1 + b2 + b3` and Layer 2->3 conserves `b1 + b2 + b3 = c1 + c2 + c3`, then end-to-end relevance is strictly conserved `a1 + a2 + a3 = c1 + c2 + c3` (`arXiv:2612.05029`)

- **Date (UTC):** 2026-12-04T19:00:01Z
- **Original author(s):** Ukyo Hayashi, Yoshimasa Tsuruoka ([arXiv:2612.05029](https://arxiv.org/abs/2612.05029))
- **Contribution:** `contributions/2026-12-04_lrp-trans-cons-lean` (#4888)
- **Verification:** Python `0/0/0` (`8c5b189f81bba5e9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Multi-Layer LRP Conservation Transitivity proving that if Layer 1->2 conserves signed relevance `a1 + a2 + a3 = b1 + b2 + b3` and Layer 2->3 conserves `b1 + b2 + b3 = c1 + c2 + c3`, then end-to-end relevance is strictly conserved `a1 + a2 + a3 = c1 + c2 + c3` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Transformer Layer-Wise Relevance Propagation Exact Two-Layer Conservation Law) (`0/0/0`):** exact arithmetic audit (`8c5b189f81bba5e9`).
