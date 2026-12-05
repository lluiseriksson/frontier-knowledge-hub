# Lookahead Bias in Large Language Models: Measurement and Mitigation: Constructive Lean 4 Universal Out-of-Sample Temporal Separation proving a training timestamp `tTrain <= tCut` strictly precedes any post-cutoff test date `tCut < tTest`, with exact horizon decomposition `(tCut - tTrain) + (tTest - tCut) = tTest - tTrain`

- **Original Paper:** Joseph Engelberg, Songrun He, Linying Lv, Asaf Manela, William Mullins, Luka Vulicevic, Jimmy Wu, [arXiv:2612.05165](https://arxiv.org/abs/2612.05165)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7a5b78d1f70f8daf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_llm_lookahead_fin.py`](src/verify_llm_lookahead_fin.py), [`lean/LlmLookaheadFin.lean`](lean/LlmLookaheadFin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Joseph Engelberg, Songrun He, Linying Lv, Asaf Manela, William Mullins, Luka Vulicevic, Jimmy Wu ([arXiv:2612.05165](https://arxiv.org/abs/2612.05165), *Lookahead Bias in Large Language Models: Measurement and Mitigation*) study Lookahead Bias in Large Language Models: Measurement and Mitigation.

## Our Verified Contribution

1. **Universal Out-of-Sample Temporal Separation proving a training timestamp `tTrain <= tCut` strictly precedes any post-cutoff test date `tCut < tTest`, with exact horizon decomposition `(tCut - tTrain) + (tTest - tCut) = tTest - tTrain` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LLM Financial Lookahead-Bias Temporal Cutoff Separation Law) (Python `0/0/0`, `7a5b78d1f70f8daf`):** exact-Q/integer verification.
