# SLED-LoRA: Streaming LoRA Expert Discovery for Metadata-Free Continual Adaptation of Large Language Models: Constructive Lean 4 Universal Adapter-Reuse Savings proving reusing existing LoRA experts on `nReuse >= 1` tasks while spawning `nSpawn` new experts (`nReuse + nSpawn = nTasks`) strictly keeps adapter bank smaller than one-per-task growth `nSpawn < nTasks`

- **Original Paper:** Shuquan Man, Kai Tong, Xiang Tan, Kaixuan Chen, Huiping Zhuang, [arXiv:2612.05200](https://arxiv.org/abs/2612.05200)
- **Date (UTC):** 2026-12-04T19:00:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`98144329d62e5ab9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sled_lora_stream.py`](src/verify_sled_lora_stream.py), [`lean/SledLoraStream.lean`](lean/SledLoraStream.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shuquan Man, Kai Tong, Xiang Tan, Kaixuan Chen, Huiping Zhuang ([arXiv:2612.05200](https://arxiv.org/abs/2612.05200), *SLED-LoRA: Streaming LoRA Expert Discovery for Metadata-Free Continual Adaptation of Large Language Models*) study SLED-LoRA: Streaming LoRA Expert Discovery for Metadata-Free Continual Adaptation of Large Language Models.

## Our Verified Contribution

1. **Universal Adapter-Reuse Savings proving reusing existing LoRA experts on `nReuse >= 1` tasks while spawning `nSpawn` new experts (`nReuse + nSpawn = nTasks`) strictly keeps adapter bank smaller than one-per-task growth `nSpawn < nTasks` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SLED-LoRA Streaming Expert-Discovery Reuse-vs-Spawn Adapter-Count Bound) (Python `0/0/0`, `98144329d62e5ab9`):** exact-Q/integer verification.
