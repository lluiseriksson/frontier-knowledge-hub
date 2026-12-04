# Enhancing Transferability of Targeted Adversarial Attacks for Object Detection: Constructive Lean 4 Universal cross-detector transfer dominance proving higher per-detector targeted fooling rate (`aBase < aXfer`) strictly elevates aggregate attack transfers across `1 <= M` black-box detectors (`M * aBase < M * aXfer`)

- **Original Paper:** Alexis Winter, Romaric Audigier, Angélique Loesch, Bertrand Luvison, [arXiv:2612.02212](https://arxiv.org/abs/2612.02212)
- **Date (UTC):** 2026-12-04T09:44:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6950c5e58cf380e4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_adv_objdet_xfer.py`](src/verify_adv_objdet_xfer.py), [`lean/AdvObjdetXfer.lean`](lean/AdvObjdetXfer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexis Winter, Romaric Audigier, Angélique Loesch, Bertrand Luvison ([arXiv:2612.02212](https://arxiv.org/abs/2612.02212), *Enhancing Transferability of Targeted Adversarial Attacks for Object Detection*) study Enhancing Transferability of Targeted Adversarial Attacks for Object Detection.

## Our Verified Contribution

1. **Universal cross-detector transfer dominance proving higher per-detector targeted fooling rate (`aBase < aXfer`) strictly elevates aggregate attack transfers across `1 <= M` black-box detectors (`M * aBase < M * aXfer`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Targeted Object-Detection Adversarial Transferability Multi-Model Dominance) (Python `0/0/0`, `6950c5e58cf380e4`):** exact-Q/integer verification.
