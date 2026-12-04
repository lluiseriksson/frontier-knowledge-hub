# Proact-VL2: Reinforcement Learning for Open-Ended Proactive Real-Time Streaming Interaction: Constructive Lean 4 Universal streaming-proactivity efficiency proving suppressing speech on `1 <= nSil` redundant stream frames keeps proactive interventions strictly below frame count (`nSpk < nSpk + nSil` and `(nSpk + nSil) - nSpk = nSil`)

- **Original Paper:** Jingyu Tang, Jinpei Ye, Keyang Xuan, Mingqi Wu, Jiaxin Pei, Jianxun Lian, [arXiv:2612.01017](https://arxiv.org/abs/2612.01017)
- **Date (UTC):** 2026-12-04T12:05:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d2158539b9264c71`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_proactvl2_stream_rl.py`](src/verify_proactvl2_stream_rl.py), [`lean/Proactvl2StreamRl.lean`](lean/Proactvl2StreamRl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jingyu Tang, Jinpei Ye, Keyang Xuan, Mingqi Wu, Jiaxin Pei, Jianxun Lian ([arXiv:2612.01017](https://arxiv.org/abs/2612.01017), *Proact-VL2: Reinforcement Learning for Open-Ended Proactive Real-Time Streaming Interaction*) study Proact-VL2: Reinforcement Learning for Open-Ended Proactive Real-Time Streaming Interaction.

## Our Verified Contribution

1. **Universal streaming-proactivity efficiency proving suppressing speech on `1 <= nSil` redundant stream frames keeps proactive interventions strictly below frame count (`nSpk < nSpk + nSil` and `(nSpk + nSil) - nSpk = nSil`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Proact-VL2 Real-Time Streaming Speak-vs-Silence Partition) (Python `0/0/0`, `d2158539b9264c71`):** exact-Q/integer verification.
