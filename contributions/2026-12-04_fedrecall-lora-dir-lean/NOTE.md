# FedReCall: Recalling Client-Specific Directions in Federated LoRA Fine-tuning: Constructive Lean 4 Universal federated-LoRA parameter identity proving combining `rGlob` shared directions with `rCli` recalled client-specific directions over model width `d` scales adapter entries additively (`(rGlob + rCli) * d = rGlob * d + rCli * d`)

- **Original Paper:** Chang Liu, Jinqian Chen, Xiangyang Yang, Jihua Zhu, [arXiv:2612.01189](https://arxiv.org/abs/2612.01189)
- **Date (UTC):** 2026-12-04T09:45:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`680f0ba0275bad58`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fedrecall_lora_dir.py`](src/verify_fedrecall_lora_dir.py), [`lean/FedrecallLoraDir.lean`](lean/FedrecallLoraDir.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chang Liu, Jinqian Chen, Xiangyang Yang, Jihua Zhu ([arXiv:2612.01189](https://arxiv.org/abs/2612.01189), *FedReCall: Recalling Client-Specific Directions in Federated LoRA Fine-tuning*) study FedReCall: Recalling Client-Specific Directions in Federated LoRA Fine-tuning.

## Our Verified Contribution

1. **Universal federated-LoRA parameter identity proving combining `rGlob` shared directions with `rCli` recalled client-specific directions over model width `d` scales adapter entries additively (`(rGlob + rCli) * d = rGlob * d + rCli * d`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FedReCall Global-Plus-Client Federated LoRA Rank Additivity) (Python `0/0/0`, `680f0ba0275bad58`):** exact-Q/integer verification.
