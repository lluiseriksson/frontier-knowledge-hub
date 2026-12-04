# Trailblazer: Speculative Trajectory Decoding for Faster Autoregressive Driving VLAs: Constructive Lean 4 Universal speculative decoding speedup proving accepting `2 <= K` trajectory tokens per verification round over `1 <= M` rounds requires strictly fewer forward passes than step-by-step autoregressive decoding (`M < M * K`)

- **Original Paper:** Haibo Hu, Lianming Huang, Qiao Li, Chun Jason Xue, [arXiv:2612.01806](https://arxiv.org/abs/2612.01806)
- **Date (UTC):** 2026-12-04T09:44:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1273640dfd253388`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_trailblazer_spec_traj.py`](src/verify_trailblazer_spec_traj.py), [`lean/TrailblazerSpecTraj.lean`](lean/TrailblazerSpecTraj.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haibo Hu, Lianming Huang, Qiao Li, Chun Jason Xue ([arXiv:2612.01806](https://arxiv.org/abs/2612.01806), *Trailblazer: Speculative Trajectory Decoding for Faster Autoregressive Driving VLAs*) study Trailblazer: Speculative Trajectory Decoding for Faster Autoregressive Driving VLAs.

## Our Verified Contribution

1. **Universal speculative decoding speedup proving accepting `2 <= K` trajectory tokens per verification round over `1 <= M` rounds requires strictly fewer forward passes than step-by-step autoregressive decoding (`M < M * K`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Trailblazer Speculative Trajectory Decoding Step Dominance) (Python `0/0/0`, `1273640dfd253388`):** exact-Q/integer verification.
