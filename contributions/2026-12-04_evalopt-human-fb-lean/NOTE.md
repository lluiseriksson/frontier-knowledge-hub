# EvalOpt: Evolving Evaluators for Open-Ended Tasks with Human Feedback: Constructive Lean 4 Universal evaluator-evolution dominance proving lowering per-item human-disagreement rate (`eEvo < eInit`) strictly reduces cumulative judging errors across `1 <= N` open-ended items (`N * eEvo < N * eInit`)

- **Original Paper:** Muzhao Tian, Anzhe Cheng, Zezi Zeng, Yifan Yang, Yan Li, Xin Gao, [arXiv:2612.02431](https://arxiv.org/abs/2612.02431)
- **Date (UTC):** 2026-12-04T09:44:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2035afebfc4a3b6c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_evalopt_human_fb.py`](src/verify_evalopt_human_fb.py), [`lean/EvaloptHumanFb.lean`](lean/EvaloptHumanFb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Muzhao Tian, Anzhe Cheng, Zezi Zeng, Yifan Yang, Yan Li, Xin Gao ([arXiv:2612.02431](https://arxiv.org/abs/2612.02431), *EvalOpt: Evolving Evaluators for Open-Ended Tasks with Human Feedback*) study EvalOpt: Evolving Evaluators for Open-Ended Tasks with Human Feedback.

## Our Verified Contribution

1. **Universal evaluator-evolution dominance proving lowering per-item human-disagreement rate (`eEvo < eInit`) strictly reduces cumulative judging errors across `1 <= N` open-ended items (`N * eEvo < N * eInit`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EvalOpt Evolved-Evaluator Human-Alignment Disagreement-Reduction Law) (Python `0/0/0`, `2035afebfc4a3b6c`):** exact-Q/integer verification.
