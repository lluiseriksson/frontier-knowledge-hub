# Not All Evidence Is Equal: Source-Sensitive Calibration in Large Language Models: Constructive Lean 4 Universal evidence-weighting monotonicity proving higher source-credibility weight (`wLo < wHi`) strictly dominates calibrated log-odds contribution for every positive evidence signal `1 <= e` (`e * wLo < e * wHi`)

- **Original Paper:** Sercan Karakaş, Yusuf Şimşek, [arXiv:2612.02065](https://arxiv.org/abs/2612.02065)
- **Date (UTC):** 2026-12-04T09:44:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c13fc24194715bbb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_src_sens_calib.py`](src/verify_src_sens_calib.py), [`lean/SrcSensCalib.lean`](lean/SrcSensCalib.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sercan Karakaş, Yusuf Şimşek ([arXiv:2612.02065](https://arxiv.org/abs/2612.02065), *Not All Evidence Is Equal: Source-Sensitive Calibration in Large Language Models*) study Not All Evidence Is Equal: Source-Sensitive Calibration in Large Language Models.

## Our Verified Contribution

1. **Universal evidence-weighting monotonicity proving higher source-credibility weight (`wLo < wHi`) strictly dominates calibrated log-odds contribution for every positive evidence signal `1 <= e` (`e * wLo < e * wHi`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Source-Sensitive LLM Calibration Reliability-Weight Dominance Law) (Python `0/0/0`, `c13fc24194715bbb`):** exact-Q/integer verification.
