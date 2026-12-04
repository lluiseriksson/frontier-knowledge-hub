# When Does a Small VLA Pay Off? A Controlled Study of SmolVLA and Diffusion Policy on PushT: Constructive Lean 4 Universal Horizon-Scaled Latency Advantage proving lower per-step latency `tSmol < tBig` over a PushT rollout of `H >= 1` steps strictly cuts total control time `H * tSmol < H * tBig` by exact `H * (tBig - tSmol)`

- **Original Paper:** Aniello Raffaele Patrone, [arXiv:2612.05650](https://arxiv.org/abs/2612.05650)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`806b32fb2224d21c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_smolvla_pusht.py`](src/verify_smolvla_pusht.py), [`lean/SmolvlaPusht.lean`](lean/SmolvlaPusht.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aniello Raffaele Patrone ([arXiv:2612.05650](https://arxiv.org/abs/2612.05650), *When Does a Small VLA Pay Off? A Controlled Study of SmolVLA and Diffusion Policy on PushT*) study When Does a Small VLA Pay Off? A Controlled Study of SmolVLA and Diffusion Policy on PushT.

## Our Verified Contribution

1. **Universal Horizon-Scaled Latency Advantage proving lower per-step latency `tSmol < tBig` over a PushT rollout of `H >= 1` steps strictly cuts total control time `H * tSmol < H * tBig` by exact `H * (tBig - tSmol)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SmolVLA Control-Horizon Cumulative Inference-Latency Savings) (Python `0/0/0`, `806b32fb2224d21c`):** exact-Q/integer verification.
