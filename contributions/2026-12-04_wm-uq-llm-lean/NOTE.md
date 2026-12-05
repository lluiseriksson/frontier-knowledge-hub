# Take It with a Grain of Salt: When Watermarking Undermines Uncertainty Quantification for LLMs: Constructive Lean 4 Universal Watermark-Calibration Degradation proving any positive watermark-induced logit distortion `1 <= eWm` strictly inflates expected calibration error `eBase < eBase + eWm` with exact attributable overhead `(eBase + eWm) - eBase = eWm`

- **Original Paper:** Mohit Singh Chauhan, Dylan Bouchard, [arXiv:2612.06243](https://arxiv.org/abs/2612.06243)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7e252dba2eeebf72`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wm_uq_llm.py`](src/verify_wm_uq_llm.py), [`lean/WmUqLlm.lean`](lean/WmUqLlm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mohit Singh Chauhan, Dylan Bouchard ([arXiv:2612.06243](https://arxiv.org/abs/2612.06243), *Take It with a Grain of Salt: When Watermarking Undermines Uncertainty Quantification for LLMs*) study Take It with a Grain of Salt: When Watermarking Undermines Uncertainty Quantification for LLMs.

## Our Verified Contribution

1. **Universal Watermark-Calibration Degradation proving any positive watermark-induced logit distortion `1 <= eWm` strictly inflates expected calibration error `eBase < eBase + eWm` with exact attributable overhead `(eBase + eWm) - eBase = eWm` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LLM Watermarking Uncertainty-Calibration Error Inflation Bound) (Python `0/0/0`, `7e252dba2eeebf72`):** exact-Q/integer verification.
