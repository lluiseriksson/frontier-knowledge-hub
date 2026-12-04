# Fast and Interpretable Sequence Classification through Lazy Rule Learning: Constructive Lean 4 Universal Lazy-Rule Early-Exit Speedup proving evaluating `rEval` rules and skipping `rSkip >= 1` remaining rules (`rEval + rSkip = rTot`) strictly undercuts eager evaluation `rEval < rTot ∧ rTot - rEval = rSkip`

- **Original Paper:** Pengju Li, Xinying Liu, Mudi Jiang, Lianyu Hu, Zengyou He, [arXiv:2612.05078](https://arxiv.org/abs/2612.05078)
- **Date (UTC):** 2026-12-04T19:00:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1361178265e31138`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lazy_rule_seq.py`](src/verify_lazy_rule_seq.py), [`lean/LazyRuleSeq.lean`](lean/LazyRuleSeq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pengju Li, Xinying Liu, Mudi Jiang, Lianyu Hu, Zengyou He ([arXiv:2612.05078](https://arxiv.org/abs/2612.05078), *Fast and Interpretable Sequence Classification through Lazy Rule Learning*) study Fast and Interpretable Sequence Classification through Lazy Rule Learning.

## Our Verified Contribution

1. **Universal Lazy-Rule Early-Exit Speedup proving evaluating `rEval` rules and skipping `rSkip >= 1` remaining rules (`rEval + rSkip = rTot`) strictly undercuts eager evaluation `rEval < rTot ∧ rTot - rEval = rSkip` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Lazy Rule-Learning Sequence Classification Early-Exit Evaluation Bound) (Python `0/0/0`, `1361178265e31138`):** exact-Q/integer verification.
