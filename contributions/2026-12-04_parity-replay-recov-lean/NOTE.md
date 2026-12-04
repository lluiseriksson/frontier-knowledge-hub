# Parity Replay: Recovering Unfiltered Rollouts from Filtered LLM Self-Training Logs: Constructive Lean 4 Universal XOR-parity recovery proving storing parity `xor a b` alongside retained rollout bit `a` exactly recovers filtered rollout bit `b` (`xor (xor a b) a = b`)

- **Original Paper:** Bo Li, Jiyu Wei, Zhanjie Zhang, [arXiv:2612.00739](https://arxiv.org/abs/2612.00739)
- **Date (UTC):** 2026-12-04T12:05:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ff67fb2cd76083ec`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_parity_replay_recov.py`](src/verify_parity_replay_recov.py), [`lean/ParityReplayRecov.lean`](lean/ParityReplayRecov.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bo Li, Jiyu Wei, Zhanjie Zhang ([arXiv:2612.00739](https://arxiv.org/abs/2612.00739), *Parity Replay: Recovering Unfiltered Rollouts from Filtered LLM Self-Training Logs*) study Parity Replay: Recovering Unfiltered Rollouts from Filtered LLM Self-Training Logs.

## Our Verified Contribution

1. **Universal XOR-parity recovery proving storing parity `xor a b` alongside retained rollout bit `a` exactly recovers filtered rollout bit `b` (`xor (xor a b) a = b`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Parity-Replay Exact Self-Inverse Boolean-XOR Rollout Recovery) (Python `0/0/0`, `ff67fb2cd76083ec`):** exact-Q/integer verification.
