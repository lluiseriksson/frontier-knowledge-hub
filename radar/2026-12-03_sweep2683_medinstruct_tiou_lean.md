# Sweep #2683 — MedInstructBench: Vision-Audio-Language Benchmark Towards Procedural Step Segmentation and Captioning in Medical Instructional Videos: Constructive Lean 4 Universal temporal-IoU bound proving `inter <= lp + lg - inter` whenever `inter <= lp` and `inter <= lg`, with exact equality `tIoU = 1` IFF `lp = inter ∧ lg = inter` (`arXiv:2612.03656`)

- **Date (UTC):** 2026-12-04T02:34:31Z
- **Original author(s):** Zihao Chen, Frédéric Li, Falco Lentzsch, Miho Ohsaki, Marcin Grzegorzek, Kimiaki Shirahama ([arXiv:2612.03656](https://arxiv.org/abs/2612.03656))
- **Contribution:** `contributions/2026-12-03_medinstruct-tiou-lean` (#2608)
- **Verification:** Python `0/0/0` (`d70b77a4902fe0d6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal temporal-IoU bound proving `inter <= lp + lg - inter` whenever `inter <= lp` and `inter <= lg`, with exact equality `tIoU = 1` IFF `lp = inter ∧ lg = inter` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MedInstructBench Procedural Step Temporal-IoU Unit Enclosure) (`0/0/0`):** exact arithmetic audit (`d70b77a4902fe0d6`).
