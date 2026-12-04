# Mureka-Synth: Unified Zero-Shot Synthesis of Singing Voices and Instruments: Constructive Lean 4 Universal CFM straight-line velocity identity proving `x(t2) - x(t1) = (t2 - t1) * (x1 - x0)` (scaled by `d`) for all time points `t1, t2` and exact endpoint recovery at `t = 0, d`

- **Original Paper:** Yijin Xing, Jianyi Chen, Changhao Jiang, Heyang Xue, Fuqiang Jiang, Hangyu Liu, [arXiv:2612.01613](https://arxiv.org/abs/2612.01613)
- **Date (UTC):** 2026-12-04T02:34:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`60bee28ab6d3559b`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_mureka_cfm_linear.py`](src/verify_mureka_cfm_linear.py), [`lean/MurekaCfmLinear.lean`](lean/MurekaCfmLinear.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yijin Xing, Jianyi Chen, Changhao Jiang, Heyang Xue, Fuqiang Jiang, Hangyu Liu ([arXiv:2612.01613](https://arxiv.org/abs/2612.01613), *Mureka-Synth: Unified Zero-Shot Synthesis of Singing Voices and Instruments*) study Mureka-Synth: Unified Zero-Shot Synthesis of Singing Voices and Instruments.

## Our Verified Contribution

1. **Universal CFM straight-line velocity identity proving `x(t2) - x(t1) = (t2 - t1) * (x1 - x0)` (scaled by `d`) for all time points `t1, t2` and exact endpoint recovery at `t = 0, d` (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mureka-Synth Conditional Flow Matching Constant-Velocity Identity) (Python `0/0/0`, `60bee28ab6d3559b`):** exact-Q/integer verification.
