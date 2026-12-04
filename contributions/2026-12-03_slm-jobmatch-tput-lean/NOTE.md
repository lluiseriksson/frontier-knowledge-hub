# Multi-Task Post-Training of Small Language Models for Industrial Job-Person Matching: From SFT Cold-Start to Reinforcement Learning: Constructive Lean 4 Universal concurrency-capacity monotonicity proving shorter response length (`0 < lSlm <= lCot`) supports `>=` concurrent requests under any fixed token budget `b` (`b / lCot <= b / lSlm`)

- **Original Paper:** Fuyuan Zhang, Xiaodong Zhong, Huabi Liang, Ping Lu, Guirong Xu, Hengyuan Cao, [arXiv:2612.04106](https://arxiv.org/abs/2612.04106)
- **Date (UTC):** 2026-12-04T02:34:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b08ab541c4b7b889`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_slm_jobmatch_tput.py`](src/verify_slm_jobmatch_tput.py), [`lean/SlmJobmatchTput.lean`](lean/SlmJobmatchTput.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fuyuan Zhang, Xiaodong Zhong, Huabi Liang, Ping Lu, Guirong Xu, Hengyuan Cao ([arXiv:2612.04106](https://arxiv.org/abs/2612.04106), *Multi-Task Post-Training of Small Language Models for Industrial Job-Person Matching: From SFT Cold-Start to Reinforcement Learning*) study Multi-Task Post-Training of Small Language Models for Industrial Job-Person Matching: From SFT Cold-Start to Reinforcement Learning.

## Our Verified Contribution

1. **Universal concurrency-capacity monotonicity proving shorter response length (`0 < lSlm <= lCot`) supports `>=` concurrent requests under any fixed token budget `b` (`b / lCot <= b / lSlm`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Industrial Job-Person Matching Short-Output SLM Concurrency Throughput Dominance) (Python `0/0/0`, `b08ab541c4b7b889`):** exact-Q/integer verification.
