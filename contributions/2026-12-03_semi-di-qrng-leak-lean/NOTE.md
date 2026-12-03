# Practical semi-device-independent quantum random number generation with information leakage: Constructive Lean 4 Universal Collision-vs-Guessing Inequality sum p_i^2 <= p_max * sum p_i (H_min <= H_2) & Fidelity Window

- **Original Paper:** Thomas Brunet, Ana Blazquez-Coido, Sadra Boreiri, Maria Ana Pereira, Mingsong Wu et al., [arXiv:2612.03494](https://arxiv.org/abs/2612.03494)
- **Date (UTC):** 2026-12-03T17:02:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4afd64bc113f43f2`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_semi_di_qrng_leak.py`](src/verify_semi_di_qrng_leak.py), [`lean/SemiDiQrngLeak.lean`](lean/SemiDiQrngLeak.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Thomas Brunet, Ana Blazquez-Coido, Sadra Boreiri, Maria Ana Pereira, Mingsong Wu et al. ([arXiv:2612.03494](https://arxiv.org/abs/2612.03494), *Practical semi-device-independent quantum random number generation with information leakage*) certify quantum randomness under preparation and measurement leakage using state-overlap lower bounds and min-entropy vs Shannon-entropy bounds.

## Our Verified Contribution

1. **Universal Collision-vs-Guessing Inequality sum p_i^2 <= p_max * sum p_i (H_min <= H_2) & Fidelity Window (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Collision-vs-Max Probability & Overlap Audit (Python `0/0/0`, `4afd64bc113f43f2`):** exact-Q/integer verification.
