# Boston Bowel Preparation Scale-Guided Semantic Priors for Prompt-Free Fecal Segmentation in Colonoscopy Images: Constructive Lean 4 Universal BBPS clinical range bound proving three colon-segment scores each bounded in `[0, 3]` (`r <= 3`, `t <= 3`, `l <= 3`) sum to a total BBPS score bounded by `9` (`r + t + l <= 9`)

- **Original Paper:** Yi Xiao, Zhiyu Dong, Chenye Zheng, Sheng Lian, Danian Ji, Linhai Zhuo, [arXiv:2612.01054](https://arxiv.org/abs/2612.01054)
- **Date (UTC):** 2026-12-04T12:05:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ebc7181ce2dc434e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bbps_colon_score.py`](src/verify_bbps_colon_score.py), [`lean/BbpsColonScore.lean`](lean/BbpsColonScore.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yi Xiao, Zhiyu Dong, Chenye Zheng, Sheng Lian, Danian Ji, Linhai Zhuo ([arXiv:2612.01054](https://arxiv.org/abs/2612.01054), *Boston Bowel Preparation Scale-Guided Semantic Priors for Prompt-Free Fecal Segmentation in Colonoscopy Images*) study Boston Bowel Preparation Scale-Guided Semantic Priors for Prompt-Free Fecal Segmentation in Colonoscopy Images.

## Our Verified Contribution

1. **Universal BBPS clinical range bound proving three colon-segment scores each bounded in `[0, 3]` (`r <= 3`, `t <= 3`, `l <= 3`) sum to a total BBPS score bounded by `9` (`r + t + l <= 9`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Boston Bowel Preparation Scale Three-Segment Clinical Score Ceiling) (Python `0/0/0`, `ebc7181ce2dc434e`):** exact-Q/integer verification.
