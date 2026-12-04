# NeuroInk: Retinomorphic Spiking Sequence Modeling for Handwritten Text Recognition: Constructive Lean 4 Universal sparse-spike energy bound proving firing `s < N` active spiking neurons per timestep at positive per-spike energy `1 <= eOp` strictly beats dense synchronous activation (`s * eOp < N * eOp`)

- **Original Paper:** Xiubo Liang, Jinxing Han, Hongyi Duan, Qizhen Jiang, Yuke Li, Haoqi Zhu, [arXiv:2612.01648](https://arxiv.org/abs/2612.01648)
- **Date (UTC):** 2026-12-04T09:44:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9055d730413fc98c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_neuroink_spike_rate.py`](src/verify_neuroink_spike_rate.py), [`lean/NeuroinkSpikeRate.lean`](lean/NeuroinkSpikeRate.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiubo Liang, Jinxing Han, Hongyi Duan, Qizhen Jiang, Yuke Li, Haoqi Zhu ([arXiv:2612.01648](https://arxiv.org/abs/2612.01648), *NeuroInk: Retinomorphic Spiking Sequence Modeling for Handwritten Text Recognition*) study NeuroInk: Retinomorphic Spiking Sequence Modeling for Handwritten Text Recognition.

## Our Verified Contribution

1. **Universal sparse-spike energy bound proving firing `s < N` active spiking neurons per timestep at positive per-spike energy `1 <= eOp` strictly beats dense synchronous activation (`s * eOp < N * eOp`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NeuroInk Retinomorphic Spiking-Event Energy Dominance) (Python `0/0/0`, `9055d730413fc98c`):** exact-Q/integer verification.
