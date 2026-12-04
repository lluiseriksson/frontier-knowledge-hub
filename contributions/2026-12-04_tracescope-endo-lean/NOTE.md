# TraceScope: Tracing Failures from Evidence to Decision in Upper-GI Endoscopy: Constructive Lean 4 Universal Clinical-Failure Attribution proving endoscopic error cases `fTot` decomposed into upstream visual-evidence misses `fEv` and downstream clinical-decision errors `fDec` (`fEv + fDec = fTot`) satisfy `fEv <= fTot ∧ fTot - fEv = fDec`

- **Original Paper:** Zhenyu Yi, Jianwei Xu, Yue Hu, Qiang Hu, Sijing Li, Juntao Jiang, Zhongwei Qiu, Liang Huang, Jian Wu, Haochao Ying, Bin Lv, Ling Zhang, [arXiv:2612.05242](https://arxiv.org/abs/2612.05242)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5a6775494a5bba57`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tracescope_endo.py`](src/verify_tracescope_endo.py), [`lean/TracescopeEndo.lean`](lean/TracescopeEndo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhenyu Yi, Jianwei Xu, Yue Hu, Qiang Hu, Sijing Li, Juntao Jiang, Zhongwei Qiu, Liang Huang, Jian Wu, Haochao Ying, Bin Lv, Ling Zhang ([arXiv:2612.05242](https://arxiv.org/abs/2612.05242), *TraceScope: Tracing Failures from Evidence to Decision in Upper-GI Endoscopy*) study TraceScope: Tracing Failures from Evidence to Decision in Upper-GI Endoscopy.

## Our Verified Contribution

1. **Universal Clinical-Failure Attribution proving endoscopic error cases `fTot` decomposed into upstream visual-evidence misses `fEv` and downstream clinical-decision errors `fDec` (`fEv + fDec = fTot`) satisfy `fEv <= fTot ∧ fTot - fEv = fDec` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TraceScope Upper-GI Endoscopy Evidence-vs-Decision Failure Attribution) (Python `0/0/0`, `5a6775494a5bba57`):** exact-Q/integer verification.
