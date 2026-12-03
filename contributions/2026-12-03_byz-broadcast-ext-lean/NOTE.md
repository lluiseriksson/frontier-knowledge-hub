# Asymptotically Round- and Communication-Optimal Byzantine Broadcast under a Dishonest Majority from a New Extension Protocol: Constructive Lean 4 Universal Dishonest-Majority Erasure-Coded Communication Savings (Factor h = n - t >= 2)

- **Original Paper:** Pierre Civit, Grigorii Emdin, Rachid Guerraoui, [arXiv:2612.01626](https://arxiv.org/abs/2612.01626)
- **Date (UTC):** 2026-12-03T17:03:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f0e4a6a4a0c1dcd1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_byz_broadcast_ext.py`](src/verify_byz_broadcast_ext.py), [`lean/ByzBroadcastExt.lean`](lean/ByzBroadcastExt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pierre Civit, Grigorii Emdin, Rachid Guerraoui ([arXiv:2612.01626](https://arxiv.org/abs/2612.01626), *Asymptotically Round- and Communication-Optimal Byzantine Broadcast under a Dishonest Majority from a New Extension Protocol*) construct an extension protocol achieving asymptotically round- and communication-optimal Byzantine Broadcast under a dishonest majority.

## Our Verified Contribution

1. **Universal Dishonest-Majority Erasure-Coded Communication Savings (Factor h = n - t >= 2) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Byzantine Broadcast Extension Bit-Savings & Dolev-Strong Audit (Python `0/0/0`, `f0e4a6a4a0c1dcd1`):** exact-Q/integer verification.
