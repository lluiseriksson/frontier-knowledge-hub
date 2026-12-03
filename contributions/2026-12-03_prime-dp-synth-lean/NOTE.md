# PRIME: A Modular Approach for Private Synthetic Data: Constructive Lean 4 Universal Support-Size Excess-Loss Strict Decay & Bilinear Per-Iteration Cost Monotonicity

- **Original Paper:** Miguel Fuentes, Brett Mullins, Cecilia Ferrando, Cameron Musco, Daniel Sheldon, [arXiv:2612.02183](https://arxiv.org/abs/2612.02183)
- **Date (UTC):** 2026-12-03T17:03:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`30f4aec331628ea4`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_prime_dp_synth.py`](src/verify_prime_dp_synth.py), [`lean/PrimeDpSynth.lean`](lean/PrimeDpSynth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Miguel Fuentes, Brett Mullins, Cecilia Ferrando, Cameron Musco, Daniel Sheldon ([arXiv:2612.02183](https://arxiv.org/abs/2612.02183), *PRIME: A Modular Approach for Private Synthetic Data*) decouple DP tabular synthesis from dense measurement sets via convex re-weighting on support size K with O(K*|M|) iteration cost and O(e^{D_2}/K) excess loss.

## Our Verified Contribution

1. **Universal Support-Size Excess-Loss Strict Decay & Bilinear Per-Iteration Cost Monotonicity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Support-Size Halving Decay & Simplex Audit (Python `0/0/0`, `30f4aec331628ea4`):** exact-Q/integer verification.
