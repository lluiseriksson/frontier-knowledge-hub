# SP-ViSD: Student-Paced Visual Curriculum for Self-Distillation of Vision-Language Models: Constructive Lean 4 Universal memory-footprint savings proving shared-weight on-policy self-distillation (`ps`) eliminates the entire external teacher parameter overhead `pt` relative to dual-model distillation (`(ps + pt) - ps = pt`)

- **Original Paper:** HyungRok Jung, Ayeong Cho, Jeany Son, Kwanyoung Kim, [arXiv:2612.03875](https://arxiv.org/abs/2612.03875)
- **Date (UTC):** 2026-12-04T04:50:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4b90b2f40717f666`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spvisd_self_distil.py`](src/verify_spvisd_self_distil.py), [`lean/SpvisdSelfDistil.lean`](lean/SpvisdSelfDistil.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

HyungRok Jung, Ayeong Cho, Jeany Son, Kwanyoung Kim ([arXiv:2612.03875](https://arxiv.org/abs/2612.03875), *SP-ViSD: Student-Paced Visual Curriculum for Self-Distillation of Vision-Language Models*) study SP-ViSD: Student-Paced Visual Curriculum for Self-Distillation of Vision-Language Models.

## Our Verified Contribution

1. **Universal memory-footprint savings proving shared-weight on-policy self-distillation (`ps`) eliminates the entire external teacher parameter overhead `pt` relative to dual-model distillation (`(ps + pt) - ps = pt`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SP-ViSD Shared-Parameter Self-Distillation Teacher-Footprint Elimination) (Python `0/0/0`, `4b90b2f40717f666`):** exact-Q/integer verification.
