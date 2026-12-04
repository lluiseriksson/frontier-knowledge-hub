# ABRAgent: An Autonomous Battery Research Agent for Evidence-Grounded Design and Physics-Guided Evaluation: Constructive Lean 4 Universal Cell-Mass Conservation proving reducing inactive packaging/electrolyte mass `mIn2 <= mIn1` at fixed total cell mass `mAct1 + mIn1 = mCell` and `mAct2 + mIn2 = mCell` monotonically boosts active electrode capacity mass `mAct1 <= mAct2`

- **Original Paper:** Yingying Wu, Kaiquan Hu, Bingyu Cao, Zishan Zhao, Changyi Ma, Xuan Song, [arXiv:2612.05305](https://arxiv.org/abs/2612.05305)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`24649d6408fd7903`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_abragent_battery.py`](src/verify_abragent_battery.py), [`lean/AbragentBattery.lean`](lean/AbragentBattery.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yingying Wu, Kaiquan Hu, Bingyu Cao, Zishan Zhao, Changyi Ma, Xuan Song ([arXiv:2612.05305](https://arxiv.org/abs/2612.05305), *ABRAgent: An Autonomous Battery Research Agent for Evidence-Grounded Design and Physics-Guided Evaluation*) study ABRAgent: An Autonomous Battery Research Agent for Evidence-Grounded Design and Physics-Guided Evaluation.

## Our Verified Contribution

1. **Universal Cell-Mass Conservation proving reducing inactive packaging/electrolyte mass `mIn2 <= mIn1` at fixed total cell mass `mAct1 + mIn1 = mCell` and `mAct2 + mIn2 = mCell` monotonically boosts active electrode capacity mass `mAct1 <= mAct2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ABRAgent Battery Cell-Mass Active-Material Fraction Conservation) (Python `0/0/0`, `24649d6408fd7903`):** exact-Q/integer verification.
