# DIAL: Diffusion Post-Training for Inference-Time Adjustable Alignment by Reward Importance and Strength: Constructive Lean 4 Universal alignment-knob monotonicity proving dialing up reward strength (`l1 < l2`) on any positive alignment reward (`1 <= r`) strictly increases the composite guided objective (`b + l1 * r < b + l2 * r`)

- **Original Paper:** Masato Ishii, Akio Hayakawa, Takashi Shibuya, Yuki Mitsufuji, [arXiv:2612.01075](https://arxiv.org/abs/2612.01075)
- **Date (UTC):** 2026-12-04T12:05:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bc4134bb6fdbf06a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dial_rew_strength.py`](src/verify_dial_rew_strength.py), [`lean/DialRewStrength.lean`](lean/DialRewStrength.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Masato Ishii, Akio Hayakawa, Takashi Shibuya, Yuki Mitsufuji ([arXiv:2612.01075](https://arxiv.org/abs/2612.01075), *DIAL: Diffusion Post-Training for Inference-Time Adjustable Alignment by Reward Importance and Strength*) study DIAL: Diffusion Post-Training for Inference-Time Adjustable Alignment by Reward Importance and Strength.

## Our Verified Contribution

1. **Universal alignment-knob monotonicity proving dialing up reward strength (`l1 < l2`) on any positive alignment reward (`1 <= r`) strictly increases the composite guided objective (`b + l1 * r < b + l2 * r`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DIAL Inference-Time Adjustable Alignment-Strength Monotonicity) (Python `0/0/0`, `bc4134bb6fdbf06a`):** exact-Q/integer verification.
