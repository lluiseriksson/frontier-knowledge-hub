# Sweep #3369 — How Do Recurrent and Attention Layers Divide Labor in Hybrid Language Models?: Constructive Lean 4 Universal hybrid-KV savings proving replacing `1 <= nRnn` global-attention layers with linear recurrent transport layers (`nAtt + nRnn = L`) strictly lowers KV-cache layer count (`nAtt < L`) (`arXiv:2612.01267`)

- **Date (UTC):** 2026-12-04T07:16:46Z
- **Original author(s):** Ke Cheng, Xin Xu, Yixiao Chen, Yuan Wang, Yue Liu, Jun Zhang ([arXiv:2612.01267](https://arxiv.org/abs/2612.01267))
- **Contribution:** `contributions/2026-12-03_hybrid-rnn-att-lean` (#3268)
- **Verification:** Python `0/0/0` (`0c193e3b8bda1378`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal hybrid-KV savings proving replacing `1 <= nRnn` global-attention layers with linear recurrent transport layers (`nAtt + nRnn = L`) strictly lowers KV-cache layer count (`nAtt < L`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Hybrid RNN-Attention Language-Model KV-Cache Layer-Reduction Dominance) (`0/0/0`):** exact arithmetic audit (`0c193e3b8bda1378`).
