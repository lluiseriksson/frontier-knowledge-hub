# MedInstructBench: Vision-Audio-Language Benchmark Towards Procedural Step Segmentation and Captioning in Medical Instructional Videos: Constructive Lean 4 Universal temporal-IoU bound proving `inter <= lp + lg - inter` whenever `inter <= lp` and `inter <= lg`, with exact equality `tIoU = 1` IFF `lp = inter ∧ lg = inter`

- **Original Paper:** Zihao Chen, Frédéric Li, Falco Lentzsch, Miho Ohsaki, Marcin Grzegorzek, Kimiaki Shirahama, [arXiv:2612.03656](https://arxiv.org/abs/2612.03656)
- **Date (UTC):** 2026-12-04T02:34:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d70b77a4902fe0d6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_medinstruct_tiou.py`](src/verify_medinstruct_tiou.py), [`lean/MedinstructTiou.lean`](lean/MedinstructTiou.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zihao Chen, Frédéric Li, Falco Lentzsch, Miho Ohsaki, Marcin Grzegorzek, Kimiaki Shirahama ([arXiv:2612.03656](https://arxiv.org/abs/2612.03656), *MedInstructBench: Vision-Audio-Language Benchmark Towards Procedural Step Segmentation and Captioning in Medical Instructional Videos*) study MedInstructBench: Vision-Audio-Language Benchmark Towards Procedural Step Segmentation and Captioning in Medical Instructional Videos.

## Our Verified Contribution

1. **Universal temporal-IoU bound proving `inter <= lp + lg - inter` whenever `inter <= lp` and `inter <= lg`, with exact equality `tIoU = 1` IFF `lp = inter ∧ lg = inter` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MedInstructBench Procedural Step Temporal-IoU Unit Enclosure) (Python `0/0/0`, `d70b77a4902fe0d6`):** exact-Q/integer verification.
