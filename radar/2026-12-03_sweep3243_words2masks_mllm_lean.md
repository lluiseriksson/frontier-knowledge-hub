# Sweep #3243 — Words to Masks: Pixel Grounding by Reading Out Pretrained MLLM Representations: Constructive Lean 4 Universal grounding-architecture savings proving reading pixel masks directly from frozen pretrained MLLM features (`pRead`) strictly avoids costly external segmenter parameters (`1 <= pSeg -> pRead < pRead + pSeg`) (`arXiv:2612.02971`)

- **Date (UTC):** 2026-12-04T04:51:28Z
- **Original author(s):** Yejie Guo, Haobo Yuan, Haotao Wang, Chung-Chi Tsai, Lee Hsin-Ying, Ming-Hsuan Yang ([arXiv:2612.02971](https://arxiv.org/abs/2612.02971))
- **Contribution:** `contributions/2026-12-03_words2masks-mllm-lean` (#3152)
- **Verification:** Python `0/0/0` (`1a8939f84f293b6a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal grounding-architecture savings proving reading pixel masks directly from frozen pretrained MLLM features (`pRead`) strictly avoids costly external segmenter parameters (`1 <= pSeg -> pRead < pRead + pSeg`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Words-to-Masks Representation Readout vs Specialist Segmenter Footprint) (`0/0/0`):** exact arithmetic audit (`1a8939f84f293b6a`).
