# Fast and Adaptive Visual Memory for Video and World Models: Constructive Lean 4 Universal tubelet-codec token-budget conservation proving 1 keyframe (`b`) plus `t - 1` sparse residual updates (`r <= b`) saves exact `(t - 1) * (b - r)` memory tokens relative to `t * b`

- **Original Paper:** Liyuan Zhu, Chao Liu, Julius Berner, Tao Sun, Ying Shen, Shengyu Huang, [arXiv:2612.04174](https://arxiv.org/abs/2612.04174)
- **Date (UTC):** 2026-12-04T02:34:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7daebc0c1a454ffa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_codecmem_tubelet.py`](src/verify_codecmem_tubelet.py), [`lean/CodecmemTubelet.lean`](lean/CodecmemTubelet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Liyuan Zhu, Chao Liu, Julius Berner, Tao Sun, Ying Shen, Shengyu Huang ([arXiv:2612.04174](https://arxiv.org/abs/2612.04174), *Fast and Adaptive Visual Memory for Video and World Models*) study Fast and Adaptive Visual Memory for Video and World Models.

## Our Verified Contribution

1. **Universal tubelet-codec token-budget conservation proving 1 keyframe (`b`) plus `t - 1` sparse residual updates (`r <= b`) saves exact `(t - 1) * (b - r)` memory tokens relative to `t * b` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CodecMem Motion-Compensated Tubelet Visual Memory Savings) (Python `0/0/0`, `7daebc0c1a454ffa`):** exact-Q/integer verification.
