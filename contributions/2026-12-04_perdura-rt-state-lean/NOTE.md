# Perdura: The Model Decides, the Runtime Keeps State: Constructive Lean 4 Universal Runtime-State Offloading Bound proving keeping `tState >= 1` persistent state tokens inside the deterministic runtime (`tDec + tState = tFull`) strictly cuts per-turn LLM context across `k >= 1` agent turns: `k * tDec < k * tFull`

- **Original Paper:** Haoyu Wang, Zhen Wang, Zhiyu Yang, Hanqing Wang, Kaichen Huang, Shuo Wang, Bo An, [arXiv:2612.05288](https://arxiv.org/abs/2612.05288)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b269e1321cb58293`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_perdura_rt_state.py`](src/verify_perdura_rt_state.py), [`lean/PerduraRtState.lean`](lean/PerduraRtState.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoyu Wang, Zhen Wang, Zhiyu Yang, Hanqing Wang, Kaichen Huang, Shuo Wang, Bo An ([arXiv:2612.05288](https://arxiv.org/abs/2612.05288), *Perdura: The Model Decides, the Runtime Keeps State*) study Perdura: The Model Decides, the Runtime Keeps State.

## Our Verified Contribution

1. **Universal Runtime-State Offloading Bound proving keeping `tState >= 1` persistent state tokens inside the deterministic runtime (`tDec + tState = tFull`) strictly cuts per-turn LLM context across `k >= 1` agent turns: `k * tDec < k * tFull` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Perdura Runtime-Managed State Offloading Prompt-Token Savings Bound) (Python `0/0/0`, `b269e1321cb58293`):** exact-Q/integer verification.
