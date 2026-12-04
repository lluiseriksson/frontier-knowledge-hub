# PureLoRA+: Rethinking Joint Training for Multimodal Continual Instruction Tuning: Constructive Lean 4 Universal Continual Adapter Rank-Envelope Bound proving per-task adapters `r1 <= rMax` and `r2 <= rMax` satisfy merged rank bound `r1 + r2 <= 2 * rMax`

- **Original Paper:** Huiyu Yi, Bogang Zhang, Yongqi Xu, Zhiming Xu, Dunwei Tu, Baile Xu, [arXiv:2612.00077](https://arxiv.org/abs/2612.00077)
- **Date (UTC):** 2026-12-04T12:06:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1dd7da710bfdc31e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_purelora_cont_it.py`](src/verify_purelora_cont_it.py), [`lean/PureloraContIt.lean`](lean/PureloraContIt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Huiyu Yi, Bogang Zhang, Yongqi Xu, Zhiming Xu, Dunwei Tu, Baile Xu ([arXiv:2612.00077](https://arxiv.org/abs/2612.00077), *PureLoRA+: Rethinking Joint Training for Multimodal Continual Instruction Tuning*) study PureLoRA+: Rethinking Joint Training for Multimodal Continual Instruction Tuning.

## Our Verified Contribution

1. **Universal Continual Adapter Rank-Envelope Bound proving per-task adapters `r1 <= rMax` and `r2 <= rMax` satisfy merged rank bound `r1 + r2 <= 2 * rMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PureLoRA+ Continual Adapter Rank-Subadditivity Budget Bound) (Python `0/0/0`, `1dd7da710bfdc31e`):** exact-Q/integer verification.
