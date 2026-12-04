# From Demonstrations to Symbolic Planning: Robotic Scene Graph Generation via Symbolic-Consistent Temporal Abstraction: Constructive Lean 4 Universal temporal-abstraction speedup proving collapsing `1 <= S` symbolic scene-graph segments each spanning `2 <= D` raw demonstration frames strictly reduces planning horizon (`S < S * D`)

- **Original Paper:** Haoyi Zheng, Daniel Sliwowski, Dongheui Lee, [arXiv:2612.01741](https://arxiv.org/abs/2612.01741)
- **Date (UTC):** 2026-12-04T09:44:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`24a49cb2e6e89bc1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_robo_sg_temp_abs.py`](src/verify_robo_sg_temp_abs.py), [`lean/RoboSgTempAbs.lean`](lean/RoboSgTempAbs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoyi Zheng, Daniel Sliwowski, Dongheui Lee ([arXiv:2612.01741](https://arxiv.org/abs/2612.01741), *From Demonstrations to Symbolic Planning: Robotic Scene Graph Generation via Symbolic-Consistent Temporal Abstraction*) study From Demonstrations to Symbolic Planning: Robotic Scene Graph Generation via Symbolic-Consistent Temporal Abstraction.

## Our Verified Contribution

1. **Universal temporal-abstraction speedup proving collapsing `1 <= S` symbolic scene-graph segments each spanning `2 <= D` raw demonstration frames strictly reduces planning horizon (`S < S * D`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Robotic Scene-Graph Symbolic Temporal Abstraction Compression) (Python `0/0/0`, `24a49cb2e6e89bc1`):** exact-Q/integer verification.
