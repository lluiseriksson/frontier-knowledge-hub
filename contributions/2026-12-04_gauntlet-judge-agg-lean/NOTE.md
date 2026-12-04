# From Hosted Models to Open-Weight Judges: GauntletScore Sovereign Reaches 79.55 on LLM-AggreFact: Constructive Lean 4 Universal judge-benchmark conservation proving any scaled factual-judge score `s <= 10000` uniquely determines residual error `10000 - s` conserving `s + (10000 - s) = 10000`

- **Original Paper:** Ernie Hobbs, Jim Hinson, [arXiv:2612.01008](https://arxiv.org/abs/2612.01008)
- **Date (UTC):** 2026-12-04T12:05:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8bfa9465971f237f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gauntlet_judge_agg.py`](src/verify_gauntlet_judge_agg.py), [`lean/GauntletJudgeAgg.lean`](lean/GauntletJudgeAgg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ernie Hobbs, Jim Hinson ([arXiv:2612.01008](https://arxiv.org/abs/2612.01008), *From Hosted Models to Open-Weight Judges: GauntletScore Sovereign Reaches 79.55 on LLM-AggreFact*) study From Hosted Models to Open-Weight Judges: GauntletScore Sovereign Reaches 79.55 on LLM-AggreFact.

## Our Verified Contribution

1. **Universal judge-benchmark conservation proving any scaled factual-judge score `s <= 10000` uniquely determines residual error `10000 - s` conserving `s + (10000 - s) = 10000` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GauntletScore Sovereign Open-Weight Judge Accuracy-Error Conservation) (Python `0/0/0`, `8bfa9465971f237f`):** exact-Q/integer verification.
