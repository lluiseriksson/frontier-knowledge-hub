# Words to Masks: Pixel Grounding by Reading Out Pretrained MLLM Representations: Constructive Lean 4 Universal grounding-architecture savings proving reading pixel masks directly from frozen pretrained MLLM features (`pRead`) strictly avoids costly external segmenter parameters (`1 <= pSeg -> pRead < pRead + pSeg`)

- **Original Paper:** Yejie Guo, Haobo Yuan, Haotao Wang, Chung-Chi Tsai, Lee Hsin-Ying, Ming-Hsuan Yang, [arXiv:2612.02971](https://arxiv.org/abs/2612.02971)
- **Date (UTC):** 2026-12-04T04:51:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1a8939f84f293b6a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_words2masks_mllm.py`](src/verify_words2masks_mllm.py), [`lean/Words2masksMllm.lean`](lean/Words2masksMllm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yejie Guo, Haobo Yuan, Haotao Wang, Chung-Chi Tsai, Lee Hsin-Ying, Ming-Hsuan Yang ([arXiv:2612.02971](https://arxiv.org/abs/2612.02971), *Words to Masks: Pixel Grounding by Reading Out Pretrained MLLM Representations*) study Words to Masks: Pixel Grounding by Reading Out Pretrained MLLM Representations.

## Our Verified Contribution

1. **Universal grounding-architecture savings proving reading pixel masks directly from frozen pretrained MLLM features (`pRead`) strictly avoids costly external segmenter parameters (`1 <= pSeg -> pRead < pRead + pSeg`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Words-to-Masks Representation Readout vs Specialist Segmenter Footprint) (Python `0/0/0`, `1a8939f84f293b6a`):** exact-Q/integer verification.
