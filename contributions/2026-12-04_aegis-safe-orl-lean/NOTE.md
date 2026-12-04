# AEGIS: Almost Surely Safe Offline Reinforcement Learning: Constructive Lean 4 Universal Almost-Sure Safety Identity proving zero unsafe trajectories `nViol = 0` under `nSafe + nViol = nRoll` guarantees full-rollout safety `nSafe = nRoll`

- **Original Paper:** Junseo Lee, Hyeokjin Kwon, Songhwai Oh, [arXiv:2612.04716](https://arxiv.org/abs/2612.04716)
- **Date (UTC):** 2026-12-04T18:58:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1d31cd3c583369be`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aegis_safe_orl.py`](src/verify_aegis_safe_orl.py), [`lean/AegisSafeOrl.lean`](lean/AegisSafeOrl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junseo Lee, Hyeokjin Kwon, Songhwai Oh ([arXiv:2612.04716](https://arxiv.org/abs/2612.04716), *AEGIS: Almost Surely Safe Offline Reinforcement Learning*) study AEGIS: Almost Surely Safe Offline Reinforcement Learning.

## Our Verified Contribution

1. **Universal Almost-Sure Safety Identity proving zero unsafe trajectories `nViol = 0` under `nSafe + nViol = nRoll` guarantees full-rollout safety `nSafe = nRoll` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AEGIS Almost-Surely-Safe Offline RL Zero-Violation Conservation) (Python `0/0/0`, `1d31cd3c583369be`):** exact-Q/integer verification.
