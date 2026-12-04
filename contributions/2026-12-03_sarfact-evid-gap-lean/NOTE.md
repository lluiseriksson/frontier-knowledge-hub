# SARFACT: Benchmarking Task Answers and Visual Evidence for SAR Vision-Language Understanding: Constructive Lean 4 Universal verification-gap equivalence proving that for `e <= a` visually supported answers among `a` nominally correct task outputs, the SAR verification gap `a - e` vanishes IFF every correct answer is visually grounded (`e = a`)

- **Original Paper:** Fengyun Wang, Zichen Tian, Jinhui Tang, Yun Liang, Qingshan Liu, Qianru Sun, [arXiv:2612.03378](https://arxiv.org/abs/2612.03378)
- **Date (UTC):** 2026-12-04T04:51:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f402d79757c41738`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sarfact_evid_gap.py`](src/verify_sarfact_evid_gap.py), [`lean/SarfactEvidGap.lean`](lean/SarfactEvidGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fengyun Wang, Zichen Tian, Jinhui Tang, Yun Liang, Qingshan Liu, Qianru Sun ([arXiv:2612.03378](https://arxiv.org/abs/2612.03378), *SARFACT: Benchmarking Task Answers and Visual Evidence for SAR Vision-Language Understanding*) study SARFACT: Benchmarking Task Answers and Visual Evidence for SAR Vision-Language Understanding.

## Our Verified Contribution

1. **Universal verification-gap equivalence proving that for `e <= a` visually supported answers among `a` nominally correct task outputs, the SAR verification gap `a - e` vanishes IFF every correct answer is visually grounded (`e = a`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SARFACT SAR Vision-Language Answer-vs-Evidence Verification-Gap Equivalence) (Python `0/0/0`, `f402d79757c41738`):** exact-Q/integer verification.
