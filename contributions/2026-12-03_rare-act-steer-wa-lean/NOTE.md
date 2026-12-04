# Action-aware visual steering for world-action models: Constructive Lean 4 Universal residual visual-steering equivalence proving action-steered representation `f_enc + df` preserves the instruction-independent frozen visual representation `f_enc` IFF steering residual `df = 0`

- **Original Paper:** Guofeng Mei, Zanxi Ruan, Qinfeng Xiao, Jaime Corsetti, Chenhan Jiang, Marco Cristani, [arXiv:2612.03768](https://arxiv.org/abs/2612.03768)
- **Date (UTC):** 2026-12-04T04:50:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2ed525e74a4db136`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rare_act_steer_wa.py`](src/verify_rare_act_steer_wa.py), [`lean/RareActSteerWa.lean`](lean/RareActSteerWa.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guofeng Mei, Zanxi Ruan, Qinfeng Xiao, Jaime Corsetti, Chenhan Jiang, Marco Cristani ([arXiv:2612.03768](https://arxiv.org/abs/2612.03768), *Action-aware visual steering for world-action models*) study Action-aware visual steering for world-action models.

## Our Verified Contribution

1. **Universal residual visual-steering equivalence proving action-steered representation `f_enc + df` preserves the instruction-independent frozen visual representation `f_enc` IFF steering residual `df = 0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RARE Action-Aware Visual Steering Frozen-Encoder Recovery Equivalence) (Python `0/0/0`, `2ed525e74a4db136`):** exact-Q/integer verification.
