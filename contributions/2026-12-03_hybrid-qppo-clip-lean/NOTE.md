# Hybrid Quantum-Classical Proximal Policy Optimization with Variational Quantum Circuits: Constructive Lean 4 Universal PPO Clipped-Surrogate Trust-Region Ceiling Theorem (L_clip <= min(r*A, hi*A))

- **Original Paper:** Sheng-Chieh Tseng, Samuel Yen-Chi Chen, Ying-Jer Kao, [arXiv:2612.02991](https://arxiv.org/abs/2612.02991)
- **Date (UTC):** 2026-12-03T21:00:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d2775a5245aa99a2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hybrid_qppo_clip.py`](src/verify_hybrid_qppo_clip.py), [`lean/HybridQppoClip.lean`](lean/HybridQppoClip.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sheng-Chieh Tseng, Samuel Yen-Chi Chen, Ying-Jer Kao ([arXiv:2612.02991](https://arxiv.org/abs/2612.02991), *Hybrid Quantum-Classical Proximal Policy Optimization with Variational Quantum Circuits*) build an end-to-end hybrid quantum-classical reinforcement learning architecture using variational quantum circuits with PPO clipping.

## Our Verified Contribution

1. **Universal PPO Clipped-Surrogate Trust-Region Ceiling Theorem (L_clip <= min(r*A, hi*A)) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Positive & Negative Advantage PPO Clipping Audit (Python `0/0/0`, `d2775a5245aa99a2`):** exact-Q/integer verification.
