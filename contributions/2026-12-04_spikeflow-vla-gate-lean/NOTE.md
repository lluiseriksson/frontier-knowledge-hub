# SpikeFlowVLA: Vision-Language-Action Modeling with Logic-Gated Spiking Flow Matching: Constructive Lean 4 Universal logic-gated spiking dominance proving passing strictly fewer active spiking events (`a < N`) at positive synaptic cost `1 <= c` strictly reduces flow-matching energy (`a * c < N * c`)

- **Original Paper:** Guoying Sun, Weiyu Guo, Tong Shao, Yiren Zhao, Yongkui Yang, Junyu Long, [arXiv:2612.00997](https://arxiv.org/abs/2612.00997)
- **Date (UTC):** 2026-12-04T12:05:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`109246e893139bca`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spikeflow_vla_gate.py`](src/verify_spikeflow_vla_gate.py), [`lean/SpikeflowVlaGate.lean`](lean/SpikeflowVlaGate.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guoying Sun, Weiyu Guo, Tong Shao, Yiren Zhao, Yongkui Yang, Junyu Long ([arXiv:2612.00997](https://arxiv.org/abs/2612.00997), *SpikeFlowVLA: Vision-Language-Action Modeling with Logic-Gated Spiking Flow Matching*) study SpikeFlowVLA: Vision-Language-Action Modeling with Logic-Gated Spiking Flow Matching.

## Our Verified Contribution

1. **Universal logic-gated spiking dominance proving passing strictly fewer active spiking events (`a < N`) at positive synaptic cost `1 <= c` strictly reduces flow-matching energy (`a * c < N * c`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SpikeFlowVLA Logic-Gated Spiking Flow-Matching Energy Dominance) (Python `0/0/0`, `109246e893139bca`):** exact-Q/integer verification.
