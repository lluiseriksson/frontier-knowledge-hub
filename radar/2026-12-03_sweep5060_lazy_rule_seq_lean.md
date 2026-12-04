# Sweep #5060 — Fast and Interpretable Sequence Classification through Lazy Rule Learning: Constructive Lean 4 Universal Lazy-Rule Early-Exit Speedup proving evaluating `rEval` rules and skipping `rSkip >= 1` remaining rules (`rEval + rSkip = rTot`) strictly undercuts eager evaluation `rEval < rTot ∧ rTot - rEval = rSkip` (`arXiv:2612.05078`)

- **Date (UTC):** 2026-12-04T19:00:07Z
- **Original author(s):** Pengju Li, Xinying Liu, Mudi Jiang, Lianyu Hu, Zengyou He ([arXiv:2612.05078](https://arxiv.org/abs/2612.05078))
- **Contribution:** `contributions/2026-12-04_lazy-rule-seq-lean` (#4914)
- **Verification:** Python `0/0/0` (`1361178265e31138`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Lazy-Rule Early-Exit Speedup proving evaluating `rEval` rules and skipping `rSkip >= 1` remaining rules (`rEval + rSkip = rTot`) strictly undercuts eager evaluation `rEval < rTot ∧ rTot - rEval = rSkip` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Lazy Rule-Learning Sequence Classification Early-Exit Evaluation Bound) (`0/0/0`):** exact arithmetic audit (`1361178265e31138`).
