# Pretrained Neural Generation of Quantum Circuits for Many-Body Dynamics: Constructive Lean 4 Universal circuit-depth dominance proving generating compact many-body circuits (`gGen < gTrot`) strictly reduces cumulative quantum gate count across `1 <= S` evolution steps (`S * gGen < S * gTrot`)

- **Original Paper:** Hui Yu, Jiangping Hu, Shi-Xin Zhang, [arXiv:2612.01203](https://arxiv.org/abs/2612.01203)
- **Date (UTC):** 2026-12-04T07:17:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3e4e0d620cfa5763`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_neural_qcirc_mb.py`](src/verify_neural_qcirc_mb.py), [`lean/NeuralQcircMb.lean`](lean/NeuralQcircMb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hui Yu, Jiangping Hu, Shi-Xin Zhang ([arXiv:2612.01203](https://arxiv.org/abs/2612.01203), *Pretrained Neural Generation of Quantum Circuits for Many-Body Dynamics*) study Pretrained Neural Generation of Quantum Circuits for Many-Body Dynamics.

## Our Verified Contribution

1. **Universal circuit-depth dominance proving generating compact many-body circuits (`gGen < gTrot`) strictly reduces cumulative quantum gate count across `1 <= S` evolution steps (`S * gGen < S * gTrot`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Neural-Generated Many-Body Quantum-Circuit Gate-Count Dominance) (Python `0/0/0`, `3e4e0d620cfa5763`):** exact-Q/integer verification.
