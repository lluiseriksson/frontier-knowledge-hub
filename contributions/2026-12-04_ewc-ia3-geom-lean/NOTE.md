# EWC-IA3: Adapter Geometry Determines Forgetting in Continual Parameter-Efficient Fine-Tuning: Constructive Lean 4 Universal EWC-IA3 Quadratic Penalty Non-Negativity proving that for any non-negative Fisher curvature `f >= 0`, regularization weight `lam >= 0`, and signed IA3 adapter displacement `d : Int`, the quadratic penalty `lam * f * (d * d) >= 0`

- **Original Paper:** Xiaoyan Li, Lanpei Li, Massimo Coppola, Vincenzo Lomonaco, Antonio Carta, [arXiv:2612.04849](https://arxiv.org/abs/2612.04849)
- **Date (UTC):** 2026-12-04T18:59:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`284cc169c841a7a2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ewc_ia3_geom.py`](src/verify_ewc_ia3_geom.py), [`lean/EwcIa3Geom.lean`](lean/EwcIa3Geom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaoyan Li, Lanpei Li, Massimo Coppola, Vincenzo Lomonaco, Antonio Carta ([arXiv:2612.04849](https://arxiv.org/abs/2612.04849), *EWC-IA3: Adapter Geometry Determines Forgetting in Continual Parameter-Efficient Fine-Tuning*) study EWC-IA3: Adapter Geometry Determines Forgetting in Continual Parameter-Efficient Fine-Tuning.

## Our Verified Contribution

1. **Universal EWC-IA3 Quadratic Penalty Non-Negativity proving that for any non-negative Fisher curvature `f >= 0`, regularization weight `lam >= 0`, and signed IA3 adapter displacement `d : Int`, the quadratic penalty `lam * f * (d * d) >= 0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EWC-IA3 Fisher-Weighted Continual-PEFT Regularization Non-Negativity) (Python `0/0/0`, `284cc169c841a7a2`):** exact-Q/integer verification.
