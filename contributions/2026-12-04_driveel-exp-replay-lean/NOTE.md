# DriveEL: Learning to Drive from Experience: Constructive Lean 4 Universal experience-accumulation identity proving batching driving episodes across three rollout eras `(e0, e1, e2)` conserves exact total experience count associatively (`(e0 + e1) + e2 = e0 + (e1 + e2)`)

- **Original Paper:** Yuehao Song, Yueting Zhu, Kaicheng Zhang, Shaoyu Chen, Hao Gao, Hui Sun, [arXiv:2612.01252](https://arxiv.org/abs/2612.01252)
- **Date (UTC):** 2026-12-04T09:45:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`230c27d9f1dbf1a9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_driveel_exp_replay.py`](src/verify_driveel_exp_replay.py), [`lean/DriveelExpReplay.lean`](lean/DriveelExpReplay.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuehao Song, Yueting Zhu, Kaicheng Zhang, Shaoyu Chen, Hao Gao, Hui Sun ([arXiv:2612.01252](https://arxiv.org/abs/2612.01252), *DriveEL: Learning to Drive from Experience*) study DriveEL: Learning to Drive from Experience.

## Our Verified Contribution

1. **Universal experience-accumulation identity proving batching driving episodes across three rollout eras `(e0, e1, e2)` conserves exact total experience count associatively (`(e0 + e1) + e2 = e0 + (e1 + e2)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DriveEL Continual Driving-Experience Accumulation Associativity) (Python `0/0/0`, `230c27d9f1dbf1a9`):** exact-Q/integer verification.
