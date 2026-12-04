# Scaling Gain Estimator: Learning to Allocate Test-Time Compute Dynamically for Vision-Language-Action Models: Constructive Lean 4 Universal dynamic-TTS sample-allocation bound proving assigning `kl <= kh` samples on `e` low-gain steps and `kh` on `h` high-gain steps saves exactly `e * (kh - kl)` candidate evaluations vs uniform `kh`

- **Original Paper:** Yangchenchen Jin, Yuning Han, Yudong Liu, Yunze Man, Lin Duan, Tamer Kahveci, [arXiv:2612.02941](https://arxiv.org/abs/2612.02941)
- **Date (UTC):** 2026-12-04T02:34:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5d8641543916257a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_scale_gain_tts_dyn.py`](src/verify_scale_gain_tts_dyn.py), [`lean/ScaleGainTtsDyn.lean`](lean/ScaleGainTtsDyn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yangchenchen Jin, Yuning Han, Yudong Liu, Yunze Man, Lin Duan, Tamer Kahveci ([arXiv:2612.02941](https://arxiv.org/abs/2612.02941), *Scaling Gain Estimator: Learning to Allocate Test-Time Compute Dynamically for Vision-Language-Action Models*) study Scaling Gain Estimator: Learning to Allocate Test-Time Compute Dynamically for Vision-Language-Action Models.

## Our Verified Contribution

1. **Universal dynamic-TTS sample-allocation bound proving assigning `kl <= kh` samples on `e` low-gain steps and `kh` on `h` high-gain steps saves exactly `e * (kh - kl)` candidate evaluations vs uniform `kh` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Scaling Gain Estimator Dynamic Test-Time Compute Allocation Savings) (Python `0/0/0`, `5d8641543916257a`):** exact-Q/integer verification.
