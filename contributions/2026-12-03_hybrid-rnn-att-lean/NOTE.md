# How Do Recurrent and Attention Layers Divide Labor in Hybrid Language Models?: Constructive Lean 4 Universal hybrid-KV savings proving replacing `1 <= nRnn` global-attention layers with linear recurrent transport layers (`nAtt + nRnn = L`) strictly lowers KV-cache layer count (`nAtt < L`)

- **Original Paper:** Ke Cheng, Xin Xu, Yixiao Chen, Yuan Wang, Yue Liu, Jun Zhang, [arXiv:2612.01267](https://arxiv.org/abs/2612.01267)
- **Date (UTC):** 2026-12-04T07:16:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0c193e3b8bda1378`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hybrid_rnn_att.py`](src/verify_hybrid_rnn_att.py), [`lean/HybridRnnAtt.lean`](lean/HybridRnnAtt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ke Cheng, Xin Xu, Yixiao Chen, Yuan Wang, Yue Liu, Jun Zhang ([arXiv:2612.01267](https://arxiv.org/abs/2612.01267), *How Do Recurrent and Attention Layers Divide Labor in Hybrid Language Models?*) study How Do Recurrent and Attention Layers Divide Labor in Hybrid Language Models?.

## Our Verified Contribution

1. **Universal hybrid-KV savings proving replacing `1 <= nRnn` global-attention layers with linear recurrent transport layers (`nAtt + nRnn = L`) strictly lowers KV-cache layer count (`nAtt < L`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hybrid RNN-Attention Language-Model KV-Cache Layer-Reduction Dominance) (Python `0/0/0`, `0c193e3b8bda1378`):** exact-Q/integer verification.
